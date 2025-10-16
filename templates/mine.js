function cookie_check (){
    cookies = document.cookie;
    if (cookies == "") {
        document.querySelector(".bodyDiv").innerHTML = `<div id="buttons">
        <button class="mainbutton" onclick='window.location.href = "/register"'>REgI$tER</button>
        <div id="hs"></div>
        <button class="mainbutton" onclick='window.location.href = "/login"'>L0gIN</button>
        </div>`
    } else {
        username = cookies.split(";")[0].split("=")[1]
        document.querySelector(".bodyDiv").innerHTML = `<p>Welcome to the Undefined!</p>
        <br>
        <p>Forum's creator: CACYH (<a style="text-decoration: none;color: rgba(125,225,125,0.75);text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 25px rgb(122, 168, 255);" href="https://t.me/CACYH_HEHE">TG</a>, <a style="text-decoration: none;color: rgba(125,225,125,0.75);text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 25px rgb(122, 168, 255);" href="/users/CACYH">Undefined profile</a>)</p>
        <br>
        <a href="/users/${username}" style="text-decoration: none;color: rgba(125,225,125,0.75);text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 25px rgb(122, 168, 255);">Your profile</a>
        <br>
        <p>Rules: </p>
        <p>    No animal husbandry</p>
        <p>    No animal abuse</p>`;
    }
}