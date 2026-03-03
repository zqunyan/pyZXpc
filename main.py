from flask import Flask, request, session, jsonify, render_template, redirect, url_for
from flask_cors import CORS
from tinydb import TinyDB, Query
import datetime

app = Flask(__name__)

# 定义Session密钥
app.secret_key = 'zxassertmanager'
# 设置Session过期时间
app.config['PERMANENT_SESSION_LIFETIME'] = datetime.timedelta(hours=1)
# app.permanent_session_lifetime = datetime.timedelta(hours=1) # 效果同上

CORS(app)  # 跨域

# 数据库操作
db = TinyDB('assets.json')
Asset = Query()

# 模拟的用户数据库（实际项目中应使用真实数据库）
USER_CREDENTIALS = {
    'zx': '123456'
}

# @app.after_request
# def log_request(response):
#     print(f"Request Path: {request.path}")
#     return response


@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('welcome'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        # 2. 验证账号密码
        # 检查用户是否存在，并且密码是否匹配
        if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
            session.permanent = True  # 会话的持久化
            session['username'] = 'zx'
            return redirect(url_for('welcome'))
        else:
            error = "账号密码错误！"

    # GET请求，或POST请求验证失败时，显示登录页面
    return render_template('login.html', error=error)


@app.route('/welcome')
def welcome():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('home.html')


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))


@app.route('/additem', methods=['POST'])
def add_item():
    try:
        data = request.get_json()

        # 检查编号是否已存在
        if data['assetId'] != '':
            if db.contains(Asset.assetId == data['assetId']):
                return jsonify({'success': False, 'message': '固定资产编号已存在'}), 400

        # 获取当前最大zxId并加1
        all_assets = db.all()
        max_zxId = max([asset.get('zxId', 0)
                       for asset in all_assets], default=0)
        new_zxId = max_zxId + 1

        # 插入数据
        db.insert({
            'zxId': new_zxId,
            'assetId': data['assetId'],
            'assetName': data['assetName'],
            'specification': data['specification'],
            'unit': data['unit'],
            'user': data['user'],
            'location': data['location'],
            'remark': data['remark']
        })

        return jsonify({'success': True, 'message': '资产信息添加成功', 'zxId': new_zxId, 'location': data['location']})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/updateitem', methods=['POST'])
def update_item():
    try:
        data = request.get_json()
        zx_id = data['zxId']

        # 检查编号是否已存在
        if data['assetId'] != '':
            if db.contains(Asset.assetId == data['assetId']):
                return jsonify({'success': False, 'message': '固定资产编号已存在'}), 400

        # 更新数据
        db.update({
            'assetId': data['assetId'],
            'assetName': data['assetName'],
            'specification': data['specification'],
            'unit': data['unit'],
            'user': data['user'],
            'location': data['location'],
            'remark': data['remark']
        }, Asset.zxId == int(zx_id))

        return jsonify({'success': True, 'message': '资产信息更新成功'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/assets', methods=['GET'])
def get_assets():
    try:
        assets = db.all()
        return jsonify({'success': True, 'data': assets})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/delete/<int:zx_id>', methods=['DELETE'])
def delete_asset(zx_id):
    try:
        print(Asset.zxId)
        print(zx_id)
        db.remove(Asset.zxId == int(zx_id))
        return jsonify({'success': True, 'message': '资产信息删除成功'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


if __name__ == '__main__':
    port = 8080
    import webbrowser
    webbrowser.open(f'http://127.0.0.1:{str(port)}')
    app.run(host='0.0.0.0', port=port, debug=True)
