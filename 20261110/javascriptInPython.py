from bs4 import BeautifulSoup
 
html = """
<!DOCTYPE html> 
<html lang="ja">
<head>
  <meta charset="utf-8">
  <title>表をjsで作る</title>
  <link rel="stylesheet" href="css/styles.css">
</head>
<body>
    	
    <div></div>
    <script>
        {
            // divタグで表を作る
            const table = document.createElement('div');
            table.classList.add('table');
            table.textContent = '表';
            document.body.appendChild(table);

            // dlタグで行を作る（今回は4つ）
            for (let i = 0; i < 4; i++) {
                const dl = document.createElement('th');
                dl.classList.add('row');
                table.appendChild(dl); 
                //　dtタグで列を作る（今回は4つ）
                for (let j = 0; j < 4; j++) {
                    const dt = document.createElement('tr');
                    dt.classList.add('cell')
                    dt.textContent = `${i}行${j}列`;
                    dl.appendChild(dt); 
                }
            }
        }

    </script>
</body>
</html>

"""
soup = BeautifulSoup(html, "html.parser")
 
# 最初のh1タグ取得
table1 = soup.table