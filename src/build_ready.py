"""Build ready.html (Study on my own) and exam.html (Practice exam) from index.html's look + their src/*_body.html.
Run: python3 src/build_ready.py"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
idx = (root / "index.html").read_text()
end = idx.index("</style>", idx.index("/* home */")) + len("</style>")
for out, body, title in [("ready.html", "ready_body.html", "Study on my own"), ("exam.html", "exam_body.html", "Practice exam")]:
    head = idx[:end].replace("<title>Study Room</title>", f"<title>{title} · Study Room</title>")
    (root / out).write_text(head + "\n" + (root / "src" / body).read_text() + "\n</body></html>\n")
    print(out, "built")
