## 起動順序 
[コマンド]<br>
UID=$(id -u) GID=$(id -g) docker compose up --build<br>
※ただしxquartsをインストール設定を行っておくこと<br>
参考：[こちら](https://qiita.com/hoto17296/items/bdb2ab24bc32b6b7f360)<br>
<br>
dockerにGUIはないのでdocker側にxquartsの操作権限を与えること<br>
