from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('base/login.html')

@app.route('/register')
def register():
    return render_template('base/register.html')
class user:
    def __init__(self, username, email):

        self.username = username
        self.email = email

@app.route('/variable')
def variable():
    hobby = '篮球'
    person = {
        'name': '张三',
        'age': 18,
    }
    context = {
        'hobby': hobby,
        'person': person,
        'user': user
    }
    user = user('李四', 'lisi@qq.com')
    #return render_template('variable.html', hobby=hobby, person=person, user=user)
    return render_template('variable.html', **context)

@app.route('/if')
def if_age():
    age = 18
    return render_template('if.html', age=age)

@app.route('/sports')
def sports():
    sports = [
        {"name": "足球", "origin": "英国", "popularity": "全球"},
        {"name": "篮球", "origin": "美国", "popularity": "全球"},
        {"name": "乒乓球", "origin": "英国", "popularity": "亚洲"},
        {"name": "网球", "origin": "法国", "popularity": "全球"},
    ]
    return render_template('for.html', sports=sports)

@app.route('/base/base')
def base():
    return render_template('base/base.html')

@app.route('/base/list')
def list():
    return render_template('base/list.html')

@app.route('/base/detail')
def detail():
    return render_template('base/detail.html')


@app.route('/base/static')
def template_static():
    return render_template('base/static.html')

@app.route('/template/base')
def template_base():
    return render_template('base/static.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
