"""Build ready.html (Final Readiness) from index.html's look + src/ready_body.html. Run: python3 src/build_ready.py"""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
idx = (root / "index.html").read_text()
end = idx.index("</style>", idx.index("/* home */")) + len("</style>")
head = idx[:end].replace("<title>Study Room</title>", "<title>Final Readiness · Study Room</title>")
(root / "ready.html").write_text(head + "\n" + (root / "src" / "ready_body.html").read_text() + "\n</body></html>\n")
print("ready.html built")
