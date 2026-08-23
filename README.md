# Django User model設計課題

Python 3.14.7、Django 6.0.8、Psycopg 3.3.4、PostgreSQL 18.6を使い、SaaS applicationのCustom Userをproject最初のmigrationから設計するstarter repositoryです。

## 課題

`accounts.User`と周辺機能を、次のaccount要件へ合わせてください。

- Django標準認証を維持するため`AbstractUser`を継承する
- `display_name`を必須field、`email`をunique fieldにする
- `AUTH_USER_MODEL = "accounts.User"`を最初のmigrationへ組み込む
- Userを参照するmodel fieldでは`settings.AUTH_USER_MODEL`を使う
- formと管理画面をactiveなUser modelと追加fieldへ対応させる
- 実行時にUserを取得するときは`get_user_model()`を使う
- passwordはDjangoのpassword処理を通してhash化する

## 環境変数

`.env.example`と同じ5変数を、秘密情報をGitへ含めずに実行環境へ設定します。

## 実行

```bash
$ python -m venv .venv
$ source .venv/bin/activate
$ python -m pip install -r requirements-dev.txt
$ python manage.py migrate
$ python manage.py user_model_report
```

## 判定

```bash
$ python manage.py check
$ pytest
$ ruff check .
$ python manage.py makemigrations --check --dry-run
```

starterではCustom Userの接続とpassword処理に関する基本動作が成功し、field制約、form、管理画面を確認する3 caseが失敗します。すべてのtestが成功し、migration driftがなければ合格です。
