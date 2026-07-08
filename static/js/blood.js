const form=document.getElementById("bloodForm");

form.addEventListener("submit",async(e)=>{

e.preventDefault();

const data=new FormData(form);

const response=await fetch("/analyze_blood",{

method:"POST",

body:data

});

const result=await response.json();

document.getElementById("result").innerHTML=`

<div class="card bg-secondary">

<div class="card-body">

<h3>${result.analysis}</h3>

</div>

</div>

`;

});