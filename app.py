from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection, fetch_as_dict

app = Flask(__name__)

# --- R: 首頁與多重篩選 (地標、標籤、價格) ---
@app.route('/')
def index():
    # 接收篩選參數
    search = request.args.get('search', '')
    loc_id = request.args.get('location')  # 對應 location_id
    tag_id = request.args.get('tag')
    min_p = request.args.get('min_price', 0)
    max_p = request.args.get('max_price', 9999)
    sort_by = request.args.get('sort', 'restaurant_id')

    conn = get_db_connection()
    cur = conn.cursor()

    # 核心查詢：Join location 以讀取 landmark [cite: 133]
    sql = """
        SELECT DISTINCT r.*, l.landmark, l.district 
        FROM restaurant r
        JOIN location l ON r.location_id = l.location_id
        LEFT JOIN restaurant_tag rt ON r.restaurant_id = rt.restaurant_id
        WHERE r.avg_price BETWEEN %s AND %s
    """
    params = [min_p, max_p]
    if search: sql += " AND r.name LIKE %s"; params.append(f"%{search}%")
    if loc_id: sql += " AND r.location_id = %s"; params.append(loc_id)
    if tag_id: sql += " AND rt.tag_id = %s"; params.append(tag_id)

    sql += f" ORDER BY r.{sort_by} DESC"
    cur.execute(sql, tuple(params))
    restaurants = fetch_as_dict(cur)

    # 獲取下拉選單所需的資料
    cur.execute("SELECT * FROM location ORDER BY location_id")
    locations = fetch_as_dict(cur)
    cur.execute("SELECT * FROM tag")
    tags = fetch_as_dict(cur)
    
    cur.close(); conn.close()
    return render_template('index.html', **locals())

# --- R & U: 詳情頁、標籤管理、評論列表 ---
@app.route('/restaurant/<int:id>')
def detail(id):
    conn = get_db_connection()
    cur = conn.cursor()
    # 取得餐廳基本資料 (含新增的 landmark)
    cur.execute("SELECT r.*, l.landmark, l.district FROM restaurant r JOIN location l ON r.location_id = l.location_id WHERE r.restaurant_id = %s", (id,))
    res = fetch_as_dict(cur)
    if not res: return "找不到餐廳", 404
    
    # 取得菜單與評論 (1:N 結構) [cite: 134, 136]
    cur.execute("SELECT d.*, c.name as cat_name FROM dish d JOIN category c ON d.category_id = c.category_id WHERE d.restaurant_id = %s", (id,))
    dishes = fetch_as_dict(cur)
    cur.execute("SELECT * FROM review WHERE restaurant_id = %s ORDER BY review_id DESC", (id,))
    reviews = fetch_as_dict(cur)
    
    # 標籤編輯邏輯 (M:N 結構) [cite: 137]
    cur.execute("SELECT tag_id FROM restaurant_tag WHERE restaurant_id = %s", (id,))
    curr_tags = [row[0] for row in cur.fetchall()]
    cur.execute("SELECT * FROM tag"); all_tags = fetch_as_dict(cur)
    
    cur.close(); conn.close()
    return render_template('detail.html', r=res[0], dishes=dishes, reviews=reviews, all_tags=all_tags, curr_tags=curr_tags)

# --- CRUD 更新與刪除路由 ---
@app.route('/update_tags/<int:res_id>', methods=['POST'])
def update_tags(res_id):
    tags = request.form.getlist('tags')
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM restaurant_tag WHERE restaurant_id = %s", (res_id,))
    for t_id in tags: cur.execute("INSERT INTO restaurant_tag (restaurant_id, tag_id) VALUES (%s, %s)", (res_id, t_id))
    conn.commit(); cur.close(); conn.close()
    return redirect(url_for('detail', id=res_id))

@app.route('/add_review/<int:res_id>', methods=['POST'])
def add_review(res_id):
    score = request.form.get('rating'); content = request.form.get('content')
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO review (review_id, restaurant_id, content, rating_score) VALUES ((SELECT COALESCE(MAX(review_id),0)+1 FROM review), %s, %s, %s)", (res_id, content, score))
    conn.commit(); cur.close(); conn.close()
    return redirect(url_for('detail', id=res_id))

@app.route('/edit_review/<int:review_id>', methods=['POST'])
def edit_review(review_id):
    score = request.form.get('rating'); content = request.form.get('content'); res_id = request.form.get('restaurant_id')
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE review SET content = %s, rating_score = %s WHERE review_id = %s", (content, score, review_id))
    conn.commit(); cur.close(); conn.close()
    return redirect(url_for('detail', id=res_id))

@app.route('/delete_review/<int:review_id>/<int:res_id>')
def delete_review(review_id, res_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM review WHERE review_id = %s", (review_id,))
    conn.commit(); cur.close(); conn.close()
    return redirect(url_for('detail', id=res_id))

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    cur = conn.cursor()
    # 利用 CASCADE 自動刪除菜單與評論 [cite: 133-138]
    cur.execute("DELETE FROM restaurant WHERE restaurant_id = %s", (id,))
    conn.commit(); cur.close(); conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)