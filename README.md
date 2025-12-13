## 起動順序 
[コマンド] 
UID=$(id -u) GID=$(id -g) docker compose up --build 
※ただしxquartsをインストール設定を行っておくこと 
参考：[こちら](https://qiita.com/hoto17296/items/bdb2ab24bc32b6b7f360) 
 
dockerにGUIはないのでdocker側にxquartsの操作権限を与えること 
