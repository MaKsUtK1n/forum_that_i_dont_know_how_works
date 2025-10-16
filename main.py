from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlite3 import connect
from uvicorn import run
from hashlib import sha256, md5, sha512
from time import time, ctime
from config import *


app = FastAPI()
app.mount("/templates", StaticFiles(directory="templates", html=True), name="templates")
templates = Jinja2Templates(directory="C:/Users/User/Desktop/forum/templates")
con = connect("main.db", check_same_thread=False, isolation_level=None)
cursor = con.cursor()
pass_symbols = "qwertyuioplkjhgfdsazxcvbnmQWERTYUIOPLKJHGFDSAZXCVBNM1234567890!@#$%^&*()_-"
username_symbols = "qwertyuioplkjhgfdsazxcvbnmQWERTYUIOPLKJHGFDSAZXCVBNM1234567890_-"


def get_advertizes():
    cursor.execute("SELECT * FROM advertizes")
    adv = cursor.fetchall()
    if adv == []:
        return None
    return adv


def pass_is_valid(password: str):
    try:
        if len(password) >= 8 and len(password) <= 128:
            for letter in list(password):
                if letter not in pass_symbols:
                    return False
        else: return False
        return True
    except: return True


def username_is_valid(username: str):
    try:
        if len(username) >= 5 and len(username) <= 32:
            for letter in list(username):
                if letter not in username_symbols:
                    return False
        else: return False
        return True
    except: return True



@app.get('/', response_class=HTMLResponse)
def main(request: Request): 
    status = is_loginned(request)
    if status is False: return HTMLResponse(  issues_html_index)
    elif status is NotImplemented or status is None:
        response = HTMLResponse(issues_html_index)
        for cookie in request.cookies:
            response.delete_cookie(cookie)
        return response
    return templates.TemplateResponse(request, "index.html")


@app.get('/logout')
def logout(request: Request):
    response = RedirectResponse('/')
    for cookit in request.cookies:
        response.delete_cookie(cookit)
    return response



@app.get('/login', response_class=HTMLResponse)
def main(request: Request, username: str = None, password: str = None):
    if username_is_valid(username) and pass_is_valid(password):
        if username is None or password is None:
            return templates.TemplateResponse(request, "login.html")
        else:
            cursor.execute("SELECT * FROM users WHERE username=?", (username,))
            data = cursor.fetchone()
            pass_hash = sha512(md5(sha256(password.encode()).hexdigest().encode()).hexdigest().encode()).hexdigest()
            if data is None or data[1] != pass_hash:
                return templates.TemplateResponse(request, "login_err.html")
            else:
                response = RedirectResponse('/')
                response.set_cookie("username", username)
                response.set_cookie("password", pass_hash)
                return response
    else:
        return templates.TemplateResponse(request, "login_err.html")


def is_loginned(request: Request):
    cookies = request.cookies
    if cookies == {}: return None
    if "username" in cookies and "password" in cookies:
        cursor.execute("SELECT * FROM users WHERE username=?", (cookies['username'],))
        data = cursor.fetchone()
        if data is None: return None
        if data[1] == cookies['password']: return True
        else: return False
    else: return NotImplemented




@app.get("/issues/{issue_id}", response_class=HTMLResponse)
def issue(request: Request, issue_id, msg_txt: str = None):
    cursor.execute("SELECT * FROM issues WHERE id=?", (issue_id,))
    issue_data = cursor.fetchone()
    status = is_loginned(request)
    cursor.execute("SELECT * FROM messages WHERE chat_id=?", (issue_id,))
    messages = cursor.fetchall()
    if status is False: return HTMLResponse(  issues_html_index)
    elif status is NotImplemented or status is None:
        response = HTMLResponse(issues_html_index)
        for cookie in request.cookies:
            response.delete_cookie(cookie)
        return response
    if not msg_txt is None:
        timestamp = time()
        showin = f'{ctime(timestamp)} {request.cookies["username"]}: {msg_txt}'
        cursor.execute("INSERT INTO messages VALUES(?,?,?,?,?)", (issue_id, request.cookies["username"], msg_txt, timestamp, len(messages) + 1))
        con.commit() 
        return RedirectResponse(f"/issues/{issue_id}", 301)
    else:
        showin = ""
    if issue_data is None:
        return RedirectResponse("/issues")
    else:
        ads = get_advertizes()
        if not ads is None:
            cursor.execute("UPDATE advertizes SET views=views+1 WHERE text=?, link=?")
            adv_text = '\n<br>\n'.join([f'<a href="{ads[1]}" style="text-decoration: none; color: rgb(191, 30, 223); text-shadow: 0 0 5px rgb(191, 30, 223), 0 0 50px rgb(212, 0, 255);">{ads[0]}</a>'])
        else:
            adv_text = ""
        msg_html = ""
        for message in messages:
            msg_html += f'{" ".join(ctime(message[3]).split()[1:4])} {message[1]}: {message[2]}\n'
        msg_html += showin
        h = issues_html.replace("%THREAD%", issue_data[-1]).replace("%ADVERTISE%", adv_text).replace("%CREATOR%", issue_data[1]).replace("%USSUE%", issue_data[2]).replace("%DATE%", " ".join(ctime(issue_data[3]).split()[1:4])).replace("%LMDATE%", ctime(issue_data[4])).replace("%MESSAGES%", msg_html)
        return HTMLResponse(h, 200)


@app.get("/create_issue")
def create_issue(request: Request, question: str = False, thread: str = False):
    status = is_loginned(request)
    if status is False: return HTMLResponse(issues_html_index)
    elif status is NotImplemented or status is None:
        response = HTMLResponse(issues_html_index)
        for cookie in request.cookies:
            response.delete_cookie(cookie)
        return response
    if question and thread:
        cursor.execute("SELECT * FROM issues")
        new_id = f'i{len(cursor.fetchall()) + 1}'
        lo = time()
        cursor.execute("INSERT INTO issues VALUES(?,?,?,?,?,?)", (new_id, request.cookies['username'], question, lo, lo, thread))
        con.commit()    
        return RedirectResponse(f"/issues/{new_id}", 301)
    cursor.execute("SELECT * FROM threads")
    options_txt = ''
    for thread in cursor.fetchall():
        options_txt += f'<option value="{thread[0]}">{thread[0].upper()}</option>'
    return HTMLResponse(create_issue_hmtl.replace("%OPTIONS%", options_txt))


@app.get("/issues")
def issues(request: Request):
    status = is_loginned(request)
    print(status)
    if status is False: return HTMLResponse(issues_html_index)
    elif status is NotImplemented or status is None:
        response = HTMLResponse(issues_html_index)
        for cookie in request.cookies:
            response.delete_cookie(cookie)
        return response
    cursor.execute("SELECT * FROM issues")
    issues_text = ''
    for issue in cursor.fetchall():
        issues_text += f'''<button class="issue_block" onclick="window.location.href = '/issues/{issue[0]}'">Author: {issue[1]} | Thread: {issue[-1]} | Question: {issue[2][:10]}</button> <br><br>'''
    return HTMLResponse(issue_html.replace("%ISSUES%", issues_text))



@app.get('/register', response_class=HTMLResponse)
def main(request: Request, username: str = None, password: str = None):
    if username_is_valid(username) and pass_is_valid(password):
        if username is None or password is None:
            return templates.TemplateResponse(request, "register.html")
        else:
            cursor.execute("SELECT * FROM users WHERE username=?", (username,))
            data = cursor.fetchone()
            pass_hash = sha512(md5(sha256(password.encode()).hexdigest().encode()).hexdigest().encode()).hexdigest()
            if not data is None:
                return templates.TemplateResponse(request, "register_err.html")
            else:
                response = RedirectResponse('/')
                response.set_cookie("username", username)
                response.set_cookie("password", pass_hash)
                cursor.execute("INSERT INTO users VALUES(?,?,?,?)", (username, pass_hash, "n0T cReaTeD", time()))
                return response
    else:
        return templates.TemplateResponse(request, "login_err.html")



@app.get("/users/{username}", response_class=HTMLResponse)
def user(request: Request, username):
    print(username, flush=True)
    if username != "stats":
        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        data = cursor.fetchone()
        ads = get_advertizes()
        if not ads is None:
            cursor.execute("UPDATE advertizes SET views=views+1 WHERE text=? link=?")
            adv_text = '\n<br>\n'.join([f'<a href="{ads[1]}" style="text-decoration: none; color: rgb(191, 30, 223); text-shadow: 0 0 5px rgb(191, 30, 223), 0 0 50px rgb(212, 0, 255);">{ads[0]}</a>'])
        else:
            adv_text = ""
        if data is None:
            return HTMLResponse(user_not_found.replace("%USERNAME%", username).replace("%ADVERTISE%", adv_text), 200)
        return HTMLResponse(user_data_html.replace("%USERNAME%", username).replace("%ADVERTISE%", adv_text).replace("%REG_DATE%", " ".join(ctime(data[3]).split()[1:4])).replace("%USERNAME%", username).replace("%DESCRIPTION%", "\n".join([f"<p>{string}</p>" for string in data[2].split("\n")])))
    return templates.TemplateResponse(request, "index.html")



run(app, host="127.0.0.1", port=80)