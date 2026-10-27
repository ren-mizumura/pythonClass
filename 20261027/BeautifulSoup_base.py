from bs4 import BeautifulSoup
 
html = """
<!DOCTYPE html> 
<html> 
    <head>
        <title>Page Title</title>
    </head> 
    <body>
        <h1 class="one" >H1_String</h1>                                                                   
        <p>おすすめ商品</p>
        <div class="description">                                                                         
            <p>とってもキュートな商品。</p>                                                               
        </div>

        <h3 class="ramen title" summary="メニュー">ラーメンメニュー</h3>
        <ul>
            <li id="syouyu" class="ramen item">醤油ラーメン</li>
            <li id="tonkotsu" class="ramen item favorite">とんこつラーメン</li>
            <li id="miso" class="ramen item">味噌ラーメン</li>
        </ul>
    </body>                                                                                               
</html> 

"""
soup = BeautifulSoup(html, "html.parser")
 
# 最初のh1タグ取得
h1 = soup.h1
print(h1)  # <h1 class="one">H1_String</h1>
         
# h1タグの属性を取得 
print(h1.attrs) # {'class': ['one']}
     
# h1タグのclassを取得                                                                                
print(h1['class'])  # ['one']
 
# h1タグのタグ名を取得
print(h1.name) # h1
 
# 最初のpタグ取得
print(soup.p) # <p>おすすめ商品</p>
 
# divタグの次のpタグ取得
print(soup.div.p) # <p>とってもキュートな商品。</p>
 
# divタグの次のpタグの内部テキストを取得
print(soup.div.p.string) # とってもキュートな商品。

# selectを使った例
print(soup.select('body div p')[0].string)


# 課題１
# 「おすすめ商品」というテキストをとってくるプログラム
print("課題１")
print(soup.p.string)

# 課題２ 
# divタグの情報をとってくるプログラム
print("課題２")
print(soup.div)

# selectとfind（オヌヌメはselect）
# 全ての要素をリストで取得
print("------------------------------")
print("find_all")
print(soup.find_all("li"))
print("------------------------------")
print("select")
print(soup.select("li"))
print("------------------------------")

# １つだけ要素を返す
print("------------------------------")
print("find")
print(soup.find("li"))
print("------------------------------")
print("select_one")
print(soup.select_one("li"))
print("------------------------------")


# 複数のタグからデータをまとめて取ってきて処理
for s in soup.find_all("li"):
    print(s.string)