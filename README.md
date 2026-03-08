📌 Discord CLI Edition

コマンドラインから Discord を操作できる、シンプルで軽量な Python 製ツールです。
低スペック環境や SSH しか使えない状況でも、気軽に Discord を扱えるように作りました。

✨ Features / 特徴

・単一ファイル（main.py）で動作

・サーバー選択・チャンネル選択の直感的な CLI UI

・/send でメッセージ送信

・メッセージの自動受信

・任意でログ保存（logs/ に保存）

・Windows / macOS / Linux 対応

・discord.py を使用

🧩 Quality / 注意事項

このプロジェクトは個人開発で作成しており、全体的にクオリティは高くありません。
最低限動くことを優先しているため、以下の点にご注意ください。

・コードは最適化されていません

・UI は環境によって崩れる場合があります

・バグが残っています

・機能は必要最低限です

・改善の余地が多くあります

それでも、「CLI から Discord を扱える」というコンセプトを形にした実験的ツールとして公開しています。
興味がある方は自由に改造・改善していただけると嬉しいです。

🛠 Requirements / 必要なもの

・Python 3.x

・discord.py

・prompt_toolkit

・colorama

🚀 How to Use / 使い方

1.Discord の Bot Token を用意

2.main.py の TOKEN= に Bot Token を記述

3.実行
python main.py

⚠ Important Notes / 注意

・Bot Token のみ対応しています。User Token は絶対に使用しないでください。

・ログには個人情報が含まれる可能性があります。取り扱いにはご注意ください。

・このツールは非公式であり、Discord とは関係ありません。

🐞 Known Issues / 既知の問題

・一部環境で UI が崩れることがあります

・チャンネル切り替え時にログが更新されない場合があります

・まれにメッセージ受信が遅れることがあります

📁 Directory Structure / ディレクトリ構成
コード
discord-cli-edition/
├── main.py
├── logs/        ← 空フォルダ（ログがここに保存されます）
└── README.md

📜 License / ライセンス

MIT License

バージョン

v0.1.0

📌 Discord CLI Edition

A simple, lightweight Python tool for controlling Discord from the command line.
Designed to let you easily use Discord even on low-spec environments or when only SSH is available.

✨ Features

・Runs from a single file (main.py)
・Intuitive CLI UI for server and channel selection
・Send messages with `/send`
・Automatically receives messages
・Optional log saving (saved in `logs/`)
・Supports Windows / macOS / Linux
・Uses discord.py

🧩 Quality / Notes

This project is a personal development effort, and overall quality is not high.
Prioritizing basic functionality, please note the following:
・Code is not optimized
・UI may break depending on your environment
・Bugs remain
・Features are minimal
・Much room for improvement
Nevertheless, it's released as an experimental tool embodying the concept of “handling Discord from the CLI.”
If interested, feel free to modify and improve it.

🛠 Requirements

・Python 3.x
・discord.py
・prompt_toolkit
・colorama

🚀 How to Use

1. Prepare your Discord Bot Token
2. Set TOKEN= in main.py with your Bot Token
3. Run
python main.py

⚠ Important Notes

・Only supports Bot Tokens. Never use a User Token.
・Logs may contain personal information. Handle with care.
・This tool is unofficial and not affiliated with Discord.

🐞 Known Issues

・UI may break in some environments
・Logs may not update when switching channels
・Message reception may occasionally be delayed

📁 Directory Structure

Code
discord-cli-edition/
├── main.py
├── logs/        ← Empty folder (logs are saved here)
└── README.md

📜 License

MIT License

Version
v0.1.0
