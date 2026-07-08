// ===============================
// AOS
// ===============================

AOS.init({

    duration:1000,

    once:true

});


// ===============================
// Navbar Scroll
// ===============================

window.addEventListener("scroll",()=>{

const nav=document.querySelector(".navbar");

if(window.scrollY>60){

nav.style.background="#0f172a";

}

else{

nav.style.background="rgba(13,110,253,.95)";

}

});


// ===============================
// Counter
// ===============================

const counters=document.querySelectorAll(".counter");

counters.forEach(counter=>{

const update=()=>{

const target=+counter.dataset.target||0;

const value=+counter.innerText.replace(/\D/g,'');

const speed=150;

const inc=Math.ceil(target/speed);

if(value<target){

counter.innerText=value+inc;

setTimeout(update,20);

}

else{

counter.innerText=target;

}

}

update();

});


// ===============================
// Typing Effect
// ===============================

const words=[

" MRI",

" X-Ray",

" ECG",

" Blood Report"

];

let i=0;

let j=0;

let current="";

let isDeleting=false;

const typing=document.getElementById("typing");

function type(){

if(!typing) return;

current=words[i];

if(isDeleting){

typing.innerHTML=current.substring(0,j--);

}else{

typing.innerHTML=current.substring(0,j++);

}

if(!isDeleting&&j===current.length){

isDeleting=true;

setTimeout(type,1200);

return;

}

if(isDeleting&&j===0){

isDeleting=false;

i++;

if(i===words.length){

i=0;

}

}

setTimeout(type,isDeleting?50:100);

}

type();