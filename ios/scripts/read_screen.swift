// スクショの文字を読んで出す（CI で、ゲームの画面が本当に出ているかを確かめる用）
import AppKit
import Vision

let image = NSImage(contentsOfFile: CommandLine.arguments[1])!.cgImage(forProposedRect: nil, context: nil, hints: nil)!
let request = VNRecognizeTextRequest()
request.recognitionLanguages = ["ja-JP", "en-US"]
try VNImageRequestHandler(cgImage: image).perform([request])
for line in request.results ?? [] { print(line.topCandidates(1)[0].string) }
