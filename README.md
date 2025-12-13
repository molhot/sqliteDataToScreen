## 起動順序 
[コマンド]<br>
UID=$(id -u) GID=$(id -g) docker compose up --build<br>
※ただしxquartsをインストール設定を行っておくこと<br>
参考：[こちら](https://qiita.com/hoto17296/items/bdb2ab24bc32b6b7f360)<br>
<br>
dockerにGUIはないのでdocker側にxquartsの操作権限を与えること<br>
<hr>

## 注意点 
ラズパイ上のファイルをできる限り軽くするため、データの管理は基本行わない<br>
特定のS3に置いておいたファイル（money.db）を取り出し<br>
python側でsqlite3を使用し読み取り描画を基本的に行う<br>
後にIOTと繋げるため、tkinterのスレッドを一つたて<br>
リクエストを処理するためのスレッドを別に用意する<br>
