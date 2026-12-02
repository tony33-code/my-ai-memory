---
type: github
status: processed
created: 2026-12-03
card_id: google-qr-sms-helper
subcategory: 浏览器扩展
graph_include: true
summary: Manifest V3 浏览器扩展，尝试把 Google 桌面端二维码验证流程切换为短信或语音验证选项。
key_points:
- README 描述的入口是 Google Cloud Console 的 Cloud Shell Verify 页面；第三方登录二维码可能再次回到二维码验证。
- 扩展用 BarcodeDetector 读取二维码，并通过 Google 账号端点及请求头规则推进验证流程。
- 代码涉及已登录会话凭据和账号验证路由；属于安全敏感的身份验证变更，未安装或验证 Google 是否接受该流程。
repositories:
- https://github.com/havenicec/google-qr-sms-helper
archive_manifests:
- storage/repositories/havenicec/google-qr-sms-helper/versions/5ea1fd6d148004ba1b739a018155241fa9f8c98c/manifest.json
record_kind: knowledge_card
discovery_urls:
- https://github.com/havenicec/google-qr-sms-helper
---

# Google QR SMS Helper

## 工作方式

固定版本 README 将其描述为 Chrome Manifest V3 扩展：从 Google Cloud Console 的 Cloud Shell 打开原生 `Verify` 页面后，读取验证二维码，并尝试跳到短信或语音方式选择页。README 特别说明，直接从第三方客户端授权页进入的二维码可能因重定向参数而返回原验证页；这是项目作者记录的使用条件。

固定版本代码中，`manifest.json` 将主机权限限定在 `accounts.google.com`、`console.cloud.google.com` 和 `g.co`。`background.js` 使用 `credentials: 'include'` 向 Google 账号端点发送请求，并通过 `declarativeNetRequest` 规则维持 iPad Mini 风格的请求头。README 还列出 Chrome、Edge、Brave 和 MIT 许可。

## 安全与兼容性

扩展会改变 Google 账号验证挑战的请求路径和设备标识，并使用浏览器当前会话凭据；这属于身份验证流程变更。仅应在自己有权管理的账号上评估，并核对 Google 当前支持的验证方式。仓库没有证明该流程获得 Google 支持；端点和挑战流程也可能变化。未安装、运行或实测账号验证。

## 来源

- Repository: https://github.com/havenicec/google-qr-sms-helper
- Discovery URL: https://github.com/havenicec/google-qr-sms-helper
- README: https://github.com/havenicec/google-qr-sms-helper/blob/5ea1fd6d148004ba1b739a018155241fa9f8c98c/README.md
- Manifest: https://github.com/havenicec/google-qr-sms-helper/blob/5ea1fd6d148004ba1b739a018155241fa9f8c98c/manifest.json
- Background worker: https://github.com/havenicec/google-qr-sms-helper/blob/5ea1fd6d148004ba1b739a018155241fa9f8c98c/background.js
- License: https://github.com/havenicec/google-qr-sms-helper/blob/5ea1fd6d148004ba1b739a018155241fa9f8c98c/LICENSE
- Capture record: `tools/2026-12-02-181544.md`
- Archived code: `storage/repositories/havenicec/google-qr-sms-helper/`
- Commit: `5ea1fd6d148004ba1b739a018155241fa9f8c98c`
- Checked: 2026-12-03
- Archive: complete, 7 tracked paths; no LFS objects or submodules.

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {
      "id": "project:havenicec/google-qr-sms-helper",
      "label": "Google QR SMS Helper",
      "type": "project"
    },
    {
      "id": "browser:manifest-v3-extension",
      "label": "Manifest V3 浏览器扩展",
      "type": "browser_extension"
    },
    {
      "id": "service:google-account-verification",
      "label": "Google 账号验证流程",
      "type": "authentication_flow"
    },
    {
      "id": "api:declarative-net-request",
      "label": "declarativeNetRequest",
      "type": "browser_api"
    }
  ],
  "edges": [
    {
      "source": "project:havenicec/google-qr-sms-helper",
      "target": "browser:manifest-v3-extension",
      "relation": "固定版本 manifest 声明该项目为 Manifest V3 扩展",
      "status": "verified",
      "evidence": "https://github.com/havenicec/google-qr-sms-helper/blob/5ea1fd6d148004ba1b739a018155241fa9f8c98c/manifest.json"
    },
    {
      "source": "project:havenicec/google-qr-sms-helper",
      "target": "service:google-account-verification",
      "relation": "README 描述将二维码验证引导到短信或语音选择页",
      "status": "source_claim",
      "evidence": "https://github.com/havenicec/google-qr-sms-helper/blob/5ea1fd6d148004ba1b739a018155241fa9f8c98c/README.md"
    },
    {
      "source": "project:havenicec/google-qr-sms-helper",
      "target": "api:declarative-net-request",
      "relation": "扩展使用动态请求规则调整 Google 验证请求头",
      "status": "verified",
      "evidence": "https://github.com/havenicec/google-qr-sms-helper/blob/5ea1fd6d148004ba1b739a018155241fa9f8c98c/background.js"
    }
  ]
}
```
