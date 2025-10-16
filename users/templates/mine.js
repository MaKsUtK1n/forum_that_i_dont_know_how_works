function cookie_check (){
    cookies = document.cookie;
    if (cookies == "") {
        document.querySelector(".bodyDiv").innerHTML = `<div id="buttons">
        <button class="mainbutton" onclick='window.location.href = "/register"'>REgI$tER</button>
        <div id="hs"></div>
        <button class="mainbutton" onclick='window.location.href = "/login"'>L0gIN</button>
        </div>`
    } else {
        document.querySelector(".bodyDiv").innerHTML = `<p>Welcome to the Undefined!</p>
        <br>
        <p>Forum's creator: CACYH (<a style="text-decoration: none; color: rgb(191, 30, 223); text-shadow: 0 0 5px rgb(191, 30, 223), 0 0 50px rgb(212, 0, 255);" href="https://t.me/CACYH_HEHE">TG</a>, <a style="text-decoration: none; color: rgb(191, 30, 223); text-shadow: 0 0 5px rgb(191, 30, 223), 0 0 50px rgb(212, 0, 255);" href="/users/CACYH">Undefined profile</a>)</p>
        <br>
        <p>Rules: </p>
        <p>    No animal husbandry</p>
        <p>    No animal abuse</p>`;
    }
}