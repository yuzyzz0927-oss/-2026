import UniformTypeIdentifiers
import WebKit

/// tsuri://app/… を、アプリに入っている Web フォルダのファイルで返す。通信はしない。
final class BundleSchemeHandler: NSObject, WKURLSchemeHandler {
    static let scheme = "tsuri"
    static let start = URL(string: "tsuri://app/index.html")!

    private let root = Bundle.main.resourceURL!.appending(path: "Web").standardizedFileURL

    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        guard let url = task.request.url else { return }
        let file = root.appending(path: url.path()).standardizedFileURL
        guard file.path().hasPrefix(root.path()), let data = try? Data(contentsOf: file) else {
            task.didFailWithError(URLError(.fileDoesNotExist))
            return
        }
        let mime = UTType(filenameExtension: file.pathExtension)?.preferredMIMEType ?? "application/octet-stream"
        let type = mime.hasPrefix("text/") ? mime + "; charset=utf-8" : mime
        let response = HTTPURLResponse(url: url, statusCode: 200, httpVersion: "HTTP/1.1", headerFields: [
            "Content-Type": type,
            "Content-Length": String(data.count),
            "Access-Control-Allow-Origin": "*",
        ])!
        task.didReceive(response)
        task.didReceive(data)
        task.didFinish()
    }

    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) {}
}
