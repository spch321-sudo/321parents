# 屬靈父母手冊 ko/ja/id/ceb 翻譯說明
來源：`src/{c1,c2,c3,l1,l2}.txt`，每行 `索引<TAB>英文`。c=手冊內容（c1–c3），l=介面文字（l1–l2）。
輸出：`tr/<lang>/<同檔名>.txt`，行數、索引、順序完全一致，格式 `索引<TAB>譯文`，一行一條，無空行。
- 文中的 ⏎（換行）、⇥（Tab）記號原樣保留；{0}{1} 等占位符、HTML 標籤、emoji、數字 321 / 920 / 235 保持原樣。
- 語氣：溫暖、屬靈、通順的母語；教會慣用詞（ko 하나님/예수님/성령님；ja 神/イエス/聖霊；id Allah/Yesus/Roh Kudus；ceb Dios/Jesus/Espiritu Santo）。
- 「Spiritual Parent」=屬靈父母（ko 영적 부모，ja 霊的な親，id orang tua rohani，ceb espirituhanong ginikanan）。全篇用語一致，可參考同語言已完成的 tr/<lang>/*.txt。
- 文中直接引用的經文，用 `BIBLE=/home/claude/spch321-sudo/bible python3 ./vq.py <lang> 書.章.節`（書名用英文全名無空白，如 1Timothy、Psalms）取得該語言聖經（ko 개역한글、ja 口語訳、id AYT、ceb Door43）原文，不要自己譯。書卷名與章節標示用該語言慣用寫法。
- 獨立經文物件（ref/text）程式會自動填入，不在檔案內。
