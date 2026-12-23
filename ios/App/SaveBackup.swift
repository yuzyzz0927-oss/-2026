import Foundation

/// セーブのひかえ。アプリの中のファイルに書くので、ブラウザ側のデータが消されても残る。
/// iPhone のバックアップにも入る。
final class SaveBackup {
    private let url: URL
    private(set) var all: [String: String]

    init() {
        let dir = URL.applicationSupportDirectory
        try? FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        url = dir.appending(path: "save.json")
        all = (try? JSONDecoder().decode([String: String].self, from: Data(contentsOf: url))) ?? [:]
    }

    func set(_ key: String, _ value: String) {
        guard all[key] != value else { return }
        all[key] = value
        do {
            try JSONEncoder().encode(all).write(to: url, options: .atomic)
        } catch {
            NSLog("セーブのひかえを書けませんでした: \(error)")
        }
    }
}
