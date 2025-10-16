function cookie_check (){
    cookies = document.cookie;
    if (cookies == "") {
        document.querySelector(".bodyDiv").innerHTML = `<div id="buttons">
        <button class="mainbutton" onclick='window.location.href = "C:/Users/User/Desktop/forum/register.html"'>REgI$tER</button>
        <div id="hs"></div>
        <button class="mainbutton" onclick='window.location.href = "C:/Users/User/Desktop/forum/login.html"'>L0gIN</button>
        </div>`
        // document.getElementsByClassName("bodyDiv").innerHTML = ;
    } else {
        alert(cookies);
    }
}