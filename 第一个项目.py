from flask import Flask, request, redirect, url_for
import config


app = Flask(__name__)
app.config.from_object(config)

@app.route('/')
def hello_world():

    # 视图函数：view function
    return 'hello firewall'



@app.route('/profile')
def profile():
    return '这是个人中心'



@app.route('/blog/<int:blog_id>')
def blog_detail(blog_id):
    return f'你的博客id是{blog_id}'



@app.route('/blog')
def blog_detail_2():
    blog_id = request.args.get('blog_id')
    return f'你的博客id是{blog_id}'



@app.route('/blog/list')
def blog_list():
    page = request.args.get('page', 1, type=int)
    size = request.args.get('size', 10, type=int)
    return f'页码：{page}，每页数量：{size}'



@app.route('/blog/add', methods=['POST', 'GET'])
def blog_add():
    return '添加博客'



@app.get('/login')
def login():
    return '登录博客'




@app.get('/public')
def public():
    name = request.args.get('name')
    
    if name is None:
        return redirect(url_for('login'))
    else:

        return f'欢迎{name}访问'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
