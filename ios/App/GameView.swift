import SwiftUI
import WebKit

/// アプリに入れた index.html（ゲーム本体）を、画面いっぱいに表示する。
struct GameView: UIViewRepresentable {
    func makeCoordinator() -> Bridge { Bridge() }

    func makeUIView(context: Context) -> WKWebView {
        let bridge = context.coordinator
        let config = WKWebViewConfiguration()
        config.setURLSchemeHandler(BundleSchemeHandler(), forURLScheme: BundleSchemeHandler.scheme)
        config.allowsInlineMediaPlayback = true
        config.mediaTypesRequiringUserActionForPlayback = []
        config.userContentController.add(bridge, name: Bridge.name)
        config.userContentController.addUserScript(
            WKUserScript(source: bridge.startScript(), injectionTime: .atDocumentStart, forMainFrameOnly: true))

        let web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = bridge
        web.isOpaque = false
        web.backgroundColor = UIColor(named: "LaunchBackground")
        web.scrollView.backgroundColor = web.backgroundColor
        web.scrollView.isScrollEnabled = false
        web.scrollView.bounces = false
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.allowsLinkPreview = false
        #if DEBUG
        web.isInspectable = true
        #endif
        web.load(URLRequest(url: BundleSchemeHandler.start))
        return web
    }

    func updateUIView(_ web: WKWebView, context: Context) {}
}

/// ゲーム（JavaScript）と iPhone のあいだの橋わたし。セーブのひかえと、しんどう。
final class Bridge: NSObject, WKScriptMessageHandler, WKNavigationDelegate {
    static let name = "app"
    private let saves = SaveBackup()

    /// ゲームより先に動くスクリプト。
    func startScript() -> String {
        let data = (try? JSONSerialization.data(withJSONObject: saves.all)) ?? Data("{}".utf8)
        let json = String(decoding: data, as: UTF8.self)
        return """
        (() => {
          const send = m => webkit.messageHandlers.\(Self.name).postMessage(m);
          // ブラウザ側のセーブが消えていたり、ひかえより古かったら、アプリのひかえから戻す。
          // （アプリを急に終わらせると、ブラウザ側は最後のセーブを書きそこねることがある）
          const at = s => { try { return JSON.parse(s).at || 0 } catch { return 0 } };
          const backup = \(json);
          for (const k in backup) {
            const cur = localStorage.getItem(k);
            if (cur === null || at(backup[k]) > at(cur)) localStorage.setItem(k, backup[k]);
            else if (at(cur) > at(backup[k])) send({ type: 'save', key: k, value: cur });
          }
          const setItem = Storage.prototype.setItem;
          Storage.prototype.setItem = function (k, v) {
            setItem.call(this, k, v);
            if (this === localStorage) send({ type: 'save', key: String(k), value: String(v) });
          };
          Object.defineProperty(navigator, 'standalone', { value: true });
          navigator.vibrate = p => { send({ type: 'vibrate', pattern: [].concat(p).map(Number) }); return true; };
        })();
        """
    }

    func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
        guard let body = message.body as? [String: Any], let type = body["type"] as? String else { return }
        switch type {
        case "save":
            if let key = body["key"] as? String, let value = body["value"] as? String { saves.set(key, value) }
        case "vibrate":
            if let pattern = body["pattern"] as? [Double] { vibrate(pattern) }
        default:
            break
        }
    }

    /// navigator.vibrate と同じ形（ふるえる・休む・ふるえる… のミリ秒）
    private func vibrate(_ pattern: [Double]) {
        var delay = 0.0
        for (i, ms) in pattern.prefix(9).enumerated() {
            if i % 2 == 0 {
                let style: UIImpactFeedbackGenerator.FeedbackStyle = ms < 30 ? .light : ms < 60 ? .medium : .heavy
                DispatchQueue.main.asyncAfter(deadline: .now() + delay) {
                    UIImpactFeedbackGenerator(style: style).impactOccurred()
                }
            }
            delay += min(max(ms, 0), 1000) / 1000
        }
    }

    /// 開くのはアプリの中のファイルだけ。
    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                 decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        decisionHandler(action.request.url?.scheme == BundleSchemeHandler.scheme ? .allow : .cancel)
    }

    /// メモリ不足などで中身が落ちたら、ひかえを入れなおして開きなおす（まっ白のままにしない）。
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        let controller = webView.configuration.userContentController
        controller.removeAllUserScripts()
        controller.addUserScript(
            WKUserScript(source: startScript(), injectionTime: .atDocumentStart, forMainFrameOnly: true))
        webView.load(URLRequest(url: BundleSchemeHandler.start))
    }
}
