import sys
import markdown
import pathlib

print(len(sys.argv))
if len(sys.argv) != 4:
    print("引数が不正です。")
    exit(1)


command = sys.argv[1]
input_file = sys.argv[2]
output_file = sys.argv[3]

if not command == "markdown":
  sys.exit(1)

def is_valid_path(path):
    path = pathlib.Path(path)
    if not path.exists():
        return False
    return True

if not is_valid_path(input_file):
    print("ファイルパスが無効です。")
    sys.exit(1)

contents = ""

with open(input_file) as f:
    contents = f.read()

html = markdown.markdown(contents)

with open(output_file, "w") as f:
        f.write(html)

print("MarkdownファイルをHTMLファイルに変換しました。")