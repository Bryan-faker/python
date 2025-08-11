from tarfile import TruncatedHeaderError

import pytest
import requests
import mysql.connector
# 创建数据库连接
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="test123",
    database="drms"
)

# Open database connection

cursor = db.cursor()
query = "select size from trade where id=1"
cursor.execute(query)
dbresult = cursor.fetchall()
params = {"shouji":"15001954091",
          "appkey":"ea4ff99ee12eddfb"}
expected_json ={
    "status": 0,
    "msg": "ok",
    "result": {
        "shouji": "15001954091",
        "province": "上海",
        "city": "上海",
        "company": "中国移动",
        "cardtype": "GSM",
        "areacode": "021"
    }
}


@pytest.fixture(autouse=True)
def func():
    print("before action")
def test_get():
    r = requests.get("https://api.jisuapi.com/shouji/query",params=params)
    result=r.json()
    print(r.status_code)
    assert r.status_code == 200
    assert r.json() == expected_json
    assert result["status"] == 0
    assert result["msg"] == "ok"
    assert result["result"]["shouji"] == "15001954091"

def test_db():
    r = requests.get("https://api.jisuapi.com/shouji/query",params=params)
    result=r.json()
    print(r.status_code)
    assert r.status_code == 200
    assert r.json() == expected_json
    assert result["status"] == 0
    assert result["msg"] == "ok"
    assert result["result"]["shouji"] == dbresult[0][0]



