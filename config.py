user_data_html = '''
<head>
    <title>Undefined</title>
    <base href="templates/">
    <link rel="shortcut icon" type="image/x-icon" href="https://commonwealth-uploads.s3.us-east-2.amazonaws.com/3a051b60-788f-4a45-ae33-0f7bb1bb22e4.1632888838186"/>
    <style>
    @import url('https://fonts.cdnfonts.com/css/born2bsporty-fs');
    @keyframes LabelDivsEffect {
    1% {opacity: 0.7;}
    100% { opacity: 1;}
}

    body {
  background: #0F0F0F;
  color: rgba(125,225,125,0.75);
  text-shadow: 0 0 5px rgb(84, 177, 84), 0 0 20px rgb(122, 255, 122);
  font-size: 4em;
  font-family: 'Born2bSporty FS', sans-serif;
}
    .Label {
    background: #0F140F;
    width: 100%;
    height: 5%;
    align-items: center;
    justify-content: start;
}

#LabelA {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 5%;
    margin-right: 10%;
    transition: 0.5s all;
}

.LabelDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 10%;
    margin-right: 10%;
    transition: 0.5s all;
}   
.LabelDiv:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

#LabelA:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

.bodyDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    text-align: center;
    color: rgba(125,225,125,0.75);
}
button {
    width: 10%;
    height: 5%;
    border: 2px solid rgba(75, 255, 75, 0.75);
    background-color: transparent;
    font-family: 'Born2bSporty FS', sans-serif;
    cursor: pointer;
    color: rgba(131, 236, 131, 0.75);  
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    font-size: 100%;
    transition: 0.5s all;
}
button:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}
    </style>
</head>
<body>
    <div class="Label">
        <a id="LabelA" href="/">Undefined</a>
        <a class="LabelDiv" href="/issues">Issues</a>
        <a class="LabelDiv" href="/threads">Threads</a>   
        <a class="LabelDiv" href="/archive">Archive</a>    
    </div>
    
    <div class="bodyDiv">
    <p>u$er %USERNAME%</p>
    <p>Regi$terEd %REG_DATE%</p>
    <p>De$cripTIon:</p>
    %DESCRIPTION%
    <br>
    %ADVERTISE%
    <button onclick="window.location.href = '/logout'">Logout</button>
    </div>
</body>
'''

user_not_found = """
<head>
    <title>Undefined</title>
    <base href="templates/">
    <link rel="shortcut icon" type="image/x-icon" href="https://commonwealth-uploads.s3.us-east-2.amazonaws.com/3a051b60-788f-4a45-ae33-0f7bb1bb22e4.1632888838186"/>
    <style>
    @import url('https://fonts.cdnfonts.com/css/born2bsporty-fs');
    @keyframes LabelDivsEffect {
    1% {opacity: 0.7;}
    100% { opacity: 1;}
}

body {
  background: #0F0F0F;
  color: rgba(125,225,125,0.75);
  text-shadow: 0 0 5px rgb(84, 177, 84), 0 0 20px rgb(122, 255, 122);
  font-size: 4em;
  font-family: 'Born2bSporty FS', sans-serif;
}
.Label {
    background: #0F140F;
    width: 100%;
    height: 5%;
    align-items: center;
    justify-content: start;
}

#LabelA {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 5%;
    margin-right: 10%;
    transition: 0.5s all;
}

.LabelDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 10%;
    margin-right: 10%;
    transition: 0.5s all;
}   
.LabelDiv:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

#LabelA:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

.bodyDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    text-align: center;
    color: rgba(125,225,125,0.75);  
    margin-left: 10%;
    margin-right: 10%;
}
body::-webkit-scrollbar {
    border-radius: 100px;
    width: 10px;
    background-color: rgb(61, 129, 61);
}

body::-webkit-scrollbar-thumb{
    background-color: rgb(109, 226, 109);
    border-radius: 10px;
}
    </style>
</head>
<body">
    <div class="Label">
        <a id="LabelA" href="/">Undefined</a>
        <a class="LabelDiv" href="/issues">Issues</a>
        <a class="LabelDiv" href="/threads">Threads</a>   
        <a class="LabelDiv" href="/archive">Archive</a>    
    </div>
    
    <div class="bodyDiv">
        U$ER %USERNAME% n0T F0unD
        <br>
        %ADVERTISE%
    </div>
</body>
"""




issues_html = '''
<head>
    <title>Undefined</title>
    <link rel="shortcut icon" type="image/x-icon" href="https://commonwealth-uploads.s3.us-east-2.amazonaws.com/3a051b60-788f-4a45-ae33-0f7bb1bb22e4.1632888838186"/>
    <style>
        @import url('https://fonts.cdnfonts.com/css/born2bsporty-fs');
.bodyDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    text-align: center;
    color: rgba(125,225,125,0.75);  
    margin-left: 10%;
    margin-right: 10%;

}

body {
    background: #0F0F0F;
    color: rgba(125,225,125,0.75);
    text-shadow: 0 0 5px rgb(84, 177, 84), 0 0 20px rgb(122, 255, 122);
    font-size: 4em;
    font-family: 'Born2bSporty FS', sans-serif;
}


@keyframes LabelDivsEffect {
    1% {opacity: 0.7;}
    100% { opacity: 1;}
}


.Label {
    background: #0F140F;
    width: 100%;
    height: 5%;
    align-items: center;
    justify-content: start;
}

#LabelA {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 5%;
    margin-right: 10%;
}

.LabelDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 10%;
    margin-right: 10%;
}

#chatbox {
    border: 2px solid rgb(101, 184, 101);
    background-color: #0F0F0F;  
    width: 100%;
    height: 60%;
    color: rgb(105, 197, 105);  
    animation: none;
    resize: none;
    text-shadow: 0 0 5px rgb(127, 255, 127), 0 0 20px rgb(122, 255, 122);
    font-size: 100%;
    overflow-y: scroll;
    font-family: 'Born2bSporty FS', sans-serif;           
}

#chatbox::-webkit-scrollbar {
    border-radius: 100px;
    width: 10px;
    background-color: rgba(44, 116, 44, 0.75);
}

#chatbox::-webkit-scrollbar-thumb{
    background-color: rgb(122, 255, 122);
    border-radius: 10px;
}

body::-webkit-scrollbar {
    border-radius: 100px;
    width: 10px;
    background-color: rgb(61, 129, 61);
}

body::-webkit-scrollbar-thumb{
    background-color: rgb(109, 226, 109);
    border-radius: 10px;
}
input {
    width: 90%;
    height: 5%;
    float: left;
    border: 2px solid rgba(75, 255, 75, 0.75);
    border-radius: 0px;
    color: rgba(131, 236, 131, 0.75);  
    background-color: transparent;
    appearance: none;
    outline: none;
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    font-size: 100%;
    font-family: 'Born2bSporty FS', sans-serif;
    border-top: none;
}
input:focus::placeholder {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}
input::placeholder {
    color: rgba(131, 236, 131, 0.75);
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
}
input:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
    transition: 0.5s all
}
input::placeholder:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}
button {
    float: left;
    width: 10%;
    height: 5%;
    border: 2px solid rgba(75, 255, 75, 0.75);
    border-top: none;
    border-left: none;
    background-color: transparent;
    font-family: 'Born2bSporty FS', sans-serif;
    cursor: pointer;
    color: rgba(131, 236, 131, 0.75);  
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    font-size: 100%;
    transition: 0.5s all;
}
button:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}
    </style>
</head>
<body>
    <div class="Label">
        <a id="LabelA" href="/">Undefined</a>
        <a class="LabelDiv" href="/issues">Issues</a>
        <a class="LabelDiv" href="/threads">Threads</a>   
        <a class="LabelDiv" href="/archive">Archive</a>    
    </div>
    
    <div class="bodyDiv">
Author: %CREATOR%<br>
Issue: %USSUE%<br>
Creating date: %DATE%<br>
Thread: %THREAD%
        <textarea id="chatbox" disabled>
%MESSAGES%
        </textarea>
        <form >
            <input type="text" name="msg_txt" minlength="1" maxlength="256" required placeholder="Enter your message">
            <button>Send</button>
        </form>
        <br>
%ADVERTISE%
    </div>
</body>
'''


issues_html_index = '''
<head>
    <title>Undefined</title>
    <base href="templates/">
    <link rel="shortcut icon" type="image/x-icon" href="images/favicon.jpg"/>
    <style>
@import url('https://fonts.cdnfonts.com/css/born2bsporty-fs');
@keyframes LabelDivsEffect {
    1% {opacity: 0.7;}
    100% { opacity: 1;}
}


.Label {
    background: #0F140F;
    width: 100%;
    height: 5%;
    align-items: center;
    justify-content: start;
}

#LabelA {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 4%;
    transition: 0.5s all;
}



#LabelA:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

.LabelDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 23%;
    transition: 0.5s all;
}

.LabelDiv:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

.bodyDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    text-align: center;
    color: rgba(125,225,125,0.75);  
    margin-left: 10%;
    margin-right: 10%;
}

#buttons {
    width:  30%;
    height: 10%;
    display: flex;
    justify-content: center;
    padding-top: 25%;
    padding-left: 35%;
}

form {
    margin-top: 20%;
    display: grid;
    justify-content: center;
}

input {
    width: 80%;
    height: 80%; 
    border: 2px solid rgba(75, 255, 75, 0.75);
    border-radius: 0px;
    color: rgba(131, 236, 131, 0.75);  
    background-color: transparent;
    appearance: none;
    outline: none;
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 50px rgb(122, 255, 122);
    font-size: 50%;
    font-family: 'Born2bSporty FS', sans-serif;
}

input:focus::placeholder {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

input::placeholder {
    color: rgba(131, 236, 131, 0.75);
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 50px rgb(122, 255, 122);
}

input:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

.acc {
    border: 2px solid rgba(75, 255, 75, 0.75);
    border-radius: 0px;
    color: rgba(131, 236, 131, 0.75);  
    background-color: transparent;
    cursor: pointer;
    width: 80%;
    height: 100%;
    text-shadow: 0 0 5px rgb(75, 160, 75), 0 0 20px rgb(122, 255, 122);
    font-size: 50%;
    font-family: 'Born2bSporty FS', sans-serif;
    transition: 0.5s all;
}

.acc:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

#hs {
    width: 10%;
}

.mainbutton {
    border: 2px solid rgba(75, 255, 75, 0.75);
    border-radius: 0px;
    color: rgba(131, 236, 131, 0.75);  
    background-color: transparent;
    cursor: pointer;
    width: 50%;
    height: 100%;
    text-shadow: 0 0 5px rgb(75, 160, 75), 0 0 20px rgb(122, 255, 122);
    font-size: 100%;
    font-family: 'Born2bSporty FS', sans-serif;
    transition: 0.5s all;
}

.mainbutton:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

form {
    justify-content: center;
}
    
body {
  background: #0F0F0F;
  color: rgba(125,225,125,0.75);
  text-shadow: 0 0 5px rgb(84, 177, 84), 0 0 20px rgb(122, 255, 122);
  font-size: 4em;
  font-family: 'Born2bSporty FS', sans-serif;
}
body::-webkit-scrollbar {
    border-radius: 100px;
    width: 10px;
    background-color: rgb(61, 129, 61);
}

body::-webkit-scrollbar-thumb{
    background-color: rgb(109, 226, 109);
    border-radius: 10px;
}
    </style>    
    <script type="text/javascript">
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
        <p>Forum's creator: CACYH (<a style="text-decoration: none;color: rgba(125,225,125,0.75);text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 25px rgb(122, 168, 255);" href="https://t.me/CACYH_HEHE">TG</a>, <a style="text-decoration: none;color: rgba(125,225,125,0.75);text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 25px rgb(122, 168, 255);" href="/users/CACYH">Undefined profile</a>)</p>
        <br>
        <a href="/users/${username}" style="text-decoration: none;color: rgba(125,225,125,0.75);text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 25px rgb(122, 168, 255);">Your profile</a>
        <br>
        <p>Rules: </p>
        <p>    No animal husbandry</p>
        <p>    No animal abuse</p>`;
    }
}
    </script>
</head>
<body onload="cookie_check()">
    <div class="Label">
        <a id="LabelA" href="/">Undefined</a>
        <a class="LabelDiv" href="/issues">Issues</a>
        <a class="LabelDiv" href="/threads">Threads</a>   
        <a class="LabelDiv" href="/archive">Archive</a>    
    </div>
    
    <div class="bodyDiv">   
    </div>
</body>
'''



issue_html = '''
<head>
    <title>Undefined</title>
    <link rel="shortcut icon" type="image/x-icon" href="https://commonwealth-uploads.s3.us-east-2.amazonaws.com/3a051b60-788f-4a45-ae33-0f7bb1bb22e4.1632888838186"/>
    <style>
        @import url('https://fonts.cdnfonts.com/css/born2bsporty-fs');
.bodyDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    text-align: center;
    color: rgba(125,225,125,0.75);
}

body {
    background: #0F0F0F;
    color: rgba(125,225,125,0.75);
    text-shadow: 0 0 5px rgb(84, 177, 84), 0 0 20px rgb(122, 255, 122);
    font-size: 4em;
    font-family: 'Born2bSporty FS', sans-serif;
}


@keyframes LabelDivsEffect {
    1% {opacity: 0.7;}
    100% { opacity: 1;}
}


.Label {
    background: #0F140F;
    width: 100%;
    height: 5%;
    align-items: center;
    justify-content: start;
}

#LabelA {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 5%;
    margin-right: 10%;
    transition: 0.5s all;
}

.LabelDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 10%;
    margin-right: 10%;
    transition: 0.5s all;
}

.LabelDiv:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

#LabelA:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

body::-webkit-scrollbar {
    border-radius: 100px;
    width: 10px;
    background-color: rgb(61, 129, 61);
}

body::-webkit-scrollbar-thumb{
    background-color: rgb(109, 226, 109);
    border-radius: 10px;
}

button {
    width: 20%;
    height: 5%;
    border: 2px solid rgba(75, 255, 75, 0.75);
    background-color: transparent;
    font-family: 'Born2bSporty FS', sans-serif;
    cursor: pointer;
    color: rgba(131, 236, 131, 0.75);  
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    font-size: 100%;
    transition: 0.5s all;
}
button:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}   

input::placeholder {
    color: rgba(131, 236, 131, 0.75);
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
}

input {
    outline: none;
    width: 30%;
    height: 5%;
    font-size: 100%;
    background-color: #0F0F0F;
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    border-left: none;
    color: rgba(131, 236, 131, 0.75);  
    border-top: none;
    border-right: none;
    border-bottom: 2px solid rgb(65, 190, 65);
    transition: 0.5s all;
    font-family: 'Born2bSporty FS', sans-serif;
}

input:focus::placeholder {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

input:hover {
    border-bottom: 2px solid rgb(112, 255, 112);
}
.issue_block {
    border: 2px solid rgba(75, 255, 75, 0.75);
    height: 7%;
    width: 100%;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    font-size: 150%;
}

.issue_block:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}


    </style>
</head>
<body>
    <div class="Label">
        <a id="LabelA" href="/">Undefined</a>
        <a class="LabelDiv" href="/issues">Issues</a>
        <a class="LabelDiv" href="/threads">Threads</a>   
        <a class="LabelDiv" href="/archive">Archive</a>   
    </div>
    
    <div class="bodyDiv">
        <br><br>
        
        <button onclick="window.location.href = '/create_issue'">
            Create issue
        </button>
        <br><br><br><br><br><br>


        %ISSUES%
    </div>
</body>
'''



create_issue_hmtl = '''
<head>
    <title>Undefined</title>
    <link rel="shortcut icon" type="image/x-icon" href="https://commonwealth-uploads.s3.us-east-2.amazonaws.com/3a051b60-788f-4a45-ae33-0f7bb1bb22e4.1632888838186"/>
    <style>
        @import url('https://fonts.cdnfonts.com/css/born2bsporty-fs');
.bodyDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    text-align: center;
    color: rgba(125,225,125,0.75);
}

body {
    background: #0F0F0F;
    color: rgba(125,225,125,0.75);
    text-shadow: 0 0 5px rgb(84, 177, 84), 0 0 20px rgb(122, 255, 122);
    font-size: 4em;
    font-family: 'Born2bSporty FS', sans-serif;
}


@keyframes LabelDivsEffect {
    1% {opacity: 0.7;}
    100% { opacity: 1;}
}


.Label {
    background: #0F140F;
    width: 100%;
    height: 5%;
    align-items: center;
    justify-content: start;
}

#LabelA {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 5%;
    margin-right: 10%;
}

.LabelDiv {
    font-size: 50%;
    animation: LabelDivsEffect 0.05s ease infinite;
    text-decoration: none;
    color: rgba(125,225,125,0.75);  
    float: left;
    margin-left: 10%;
    margin-right: 10%;
}


.LabelDiv:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

#LabelA:hover {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}


body::-webkit-scrollbar {
    border-radius: 100px;
    width: 10px;
    background-color: rgb(61, 129, 61);
}

body::-webkit-scrollbar-thumb{
    background-color: rgb(109, 226, 109);
    border-radius: 10px;
}

button {
    float: left;
    margin-left: 16%;
    width: 15%;
    height: 5%;
    border: 2px solid rgba(75, 255, 75, 0.75);
    background-color: transparent;
    font-family: 'Born2bSporty FS', sans-serif;
    cursor: pointer;
    color: rgba(131, 236, 131, 0.75);  
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    font-size: 100%;
    transition: 0.5s all;
}
button:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}


input {
    outline: none;
    width: 30%;
    height: 5%;
    font-size: 100%;
    background-color: #0F0F0F;
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    border-left: none;
    color: rgba(131, 236, 131, 0.75);  
    border-top: none;
    border-right: none;
    border-bottom: 2px solid rgb(65, 190, 65);
    transition: 0.5s all;
    font-family: 'Born2bSporty FS', sans-serif;
}

input:focus::placeholder {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

input:hover {
    border-bottom: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}
input::placeholder {
    transition: 0.5s all;
    color: rgba(131, 236, 131, 0.75);
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
}

input:hover::placeholder {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

input:focus::placeholder {
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}

select {
    float: left;
    outline: none;
    width: 15%;
    height: 5%;
    border: 2px solid rgba(75, 255, 75, 0.75);
    background-color: transparent;
    font-family: 'Born2bSporty FS', sans-serif;
    cursor: pointer;
    color: rgba(131, 236, 131, 0.75);  
    text-shadow: 0 0 5px rgb(122, 255, 122), 0 0 25px rgb(122, 255, 122);
    font-size: 100%;
    transition: 0.5s all;
    appearance: none;
}

select:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}
option {
    background-color: #0F0F0F;
    text-align: center;
}
option:hover {
    border: 2px solid rgb(122, 168, 255);
    text-shadow: 0 0 5px rgb(124, 122, 255), 0 0 40px rgb(122, 168, 255);
}
#shit {
    padding-left: 35%;
}
    </style>
</head>
<body>
    <div class="Label">
        <a id="LabelA" href="/">Undefined</a>
        <a class="LabelDiv" href="/chat">Chat</a>
        <a class="LabelDiv" href="/threads">Threads</a>   
        <a class="LabelDiv" href="/archive">Archive</a>   
    </div>
    
    <div class="bodyDiv">
        <br> <br> <br> <br> <br> <br> <br>
        Enter Issue question
        <br><br>
        <form action="">
            <input type="text" required name="question" placeholder="Enter issue question" minlength="10" maxlength="256"> 
            <br> <br>
            <div id="shit">
            <select name="thread" required >
                %OPTIONS%
            </select>
            <button type="submit">Submit</button>
        </div>
            
            
    </form>
    
    </div>
</body>
'''