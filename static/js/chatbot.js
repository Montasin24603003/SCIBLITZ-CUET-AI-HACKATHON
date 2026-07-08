const form=document.getElementById("chatForm");

form.addEventListener("submit",async(e)=>{

e.preventDefault();

const q=document.getElementById("question").value;

const response=await fetch("/ask_ai",{

method:"POST",

headers:{
"Content-Type":"application/x-www-form-urlencoded"
},

body:new URLSearchParams({

question:q

})

});

const data=await response.json();

const chat=document.getElementById("chatbox");

chat.innerHTML+=`

<div class="user">

<b>You:</b>

${q}

</div>

<div class="bot">

<b>AI:</b>

${data.answer}

</div>

`;

document.getElementById("question").value="";

chat.scrollTop=chat.scrollHeight;

});