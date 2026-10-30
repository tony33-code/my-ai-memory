"""Add the unified state folder to a stopped Syncthing configuration; preview by default."""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import xml.etree.ElementTree as ET


def configure(root, config_path, apply=False):
    root, config_path = Path(root).resolve(), Path(config_path).resolve()
    if os.name == 'nt':
        running = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq syncthing.exe', '/FO', 'CSV', '/NH'],
                                 capture_output=True, timeout=10).stdout.lower()
        if b'"syncthing.exe"' in running:
            raise ValueError('Stop Syncthing before editing its configuration')
    original = config_path.read_bytes()
    tree = ET.fromstring(original)
    gui = tree.find('gui')
    address = gui.findtext('address', '127.0.0.1:8384') if gui is not None else '127.0.0.1:8384'
    host, port = address.rsplit(':', 1)
    host = host.strip('[]')
    if host in ('0.0.0.0', '::'):
        host = '127.0.0.1'
    if host not in ('127.0.0.1', 'localhost', '::1'):
        raise ValueError('Only a loopback Syncthing management address is supported')
    # A refused connect can be delayed by Windows filtering; an exclusive bind proves no listener.
    try:
        with socket.socket(socket.AF_INET6 if ':' in host else socket.AF_INET, socket.SOCK_STREAM) as probe:
            if hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
                probe.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            probe.bind((host, int(port)))
    except OSError as error:
        raise ValueError('Syncthing management port is occupied; stop it before changing configuration') from error
    folder_id = 'my-ai-memory-state'
    target = root / 'storage/state'
    template = tree.find("folder[@id='my-ai-memory-web']")
    if template is None:
        raise ValueError('Existing trusted web sync folder not found; configure the peer explicitly')
    if any(d.get('encryptionPassword') or d.findtext('encryptionPassword') for d in template.findall('device')):
        raise ValueError('An encrypted folder needs its own password; configure state sharing explicitly')
    expected_devices = {device.get('id') for device in template.findall('device') if device.get('id')}
    if not expected_devices:
        raise ValueError('Trusted web sync folder has no peer devices; configure the peer explicitly')
    existing = tree.find(f"folder[@id='{folder_id}']")
    if existing is not None:
        if Path(existing.get('path', '')).resolve() != target or existing.get('type') != 'sendreceive':
            raise ValueError('Existing state folder differs; preserve it and review manually')
        paused = existing.find('paused')
        if ((paused is not None and (paused.text or '').strip().lower() != 'false') or
                {device.get('id') for device in existing.findall('device') if device.get('id')} != expected_devices):
            raise ValueError('Existing state folder is paused or its trusted devices differ; review it manually')
        return {'status': 'already_configured', 'folder_id': folder_id, 'path': str(target)}
    folder = copy.deepcopy(template)
    folder.set('id', folder_id); folder.set('label', 'My AI Memory state'); folder.set('path', str(target))
    folder.set('type', 'sendreceive'); folder.set('rescanIntervalS', '3600')
    folder.set('fsWatcherEnabled', 'true'); folder.set('fsWatcherDelayS', '2')
    paused = folder.find('paused')
    if paused is None:
        paused = ET.SubElement(folder, 'paused')
    paused.text = 'false'
    tree.append(folder)
    result = {'status': 'preview', 'folder_id': folder_id, 'path': str(target),
              'shared_devices': len(folder.findall('device')), 'original_folders_preserved': True,
              'syncthing_started': False, 'peer_confirmed': False}
    if not apply:
        return result
    if config_path.read_bytes() != original:
        raise ValueError('Configuration changed during preparation; retry')
    backup = config_path.with_name(config_path.name + '.state-backup-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
    shutil.copy2(config_path, backup)
    target.mkdir(parents=True, exist_ok=True)
    (target / '.stfolder').mkdir(exist_ok=True)
    ignore = target / '.stignore'
    if not ignore.exists():
        ignore.write_text('*.tmp\n', encoding='utf-8')
    ET.indent(tree)
    data = ET.tostring(tree, encoding='utf-8', xml_declaration=True)
    fd, temporary = tempfile.mkstemp(dir=config_path.parent, prefix='.state-config-')
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
        if hashlib.sha256(config_path.read_bytes()).digest() != hashlib.sha256(original).digest():
            raise ValueError('Configuration changed; backup retained, original left intact')
        os.replace(temporary, config_path)
    finally:
        Path(temporary).unlink(missing_ok=True)
    return {**result, 'status': 'configured', 'backup': str(backup)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--config', type=Path, default=Path(os.environ.get('LOCALAPPDATA', '.')) / 'Syncthing/config.xml')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        print(json.dumps(configure(args.root, args.config, args.apply), ensure_ascii=False, indent=2))
    except (OSError, ValueError, ET.ParseError) as error:
        parser.exit(1, str(error) + '\n')
