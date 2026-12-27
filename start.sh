#!/bin/bash
# 產生 1-1 要用的兩個分支：兩位同事各改了一項課程資訊。
set -euo pipefail
cd "$(dirname "$0")"
[ -z "$(git status --porcelain)" ] || { echo "還有沒存檔（commit）的修改，請先處理。"; exit 1; }
git switch -q main
git pull -q --ff-only
make_branch() {   # 分支名稱 欄位 新內容 說明
  if git ls-remote --exit-code --heads origin "$1" >/dev/null; then echo "$1 已經存在，跳過"; return; fi
  git switch -q -C "$1" main
  sed -i.bak "s|\"$2\": \"[^\"]*\"|\"$2\": \"$3\"|" data/course.json && rm -f data/course.json.bak
  git commit -q -am "$4"
  git push -q -u origin "$1"
  echo "已建立分支 $1：$4"
}
make_branch update-date date "每週六 09:00–17:00" "上課時間改成整天"
make_branch update-place place "台北教室 3 樓" "上課地點改到台北教室"
git switch -q main
echo "完成。接下來到 GitHub，為這兩個分支各開一個 PR。"
