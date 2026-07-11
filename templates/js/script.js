let pass=document.getElementById("password");

if(pass){

pass.addEventListener("keyup",function(){

let p=this.value;

let score=0;

if(p.length>=8) score++;

if(/[A-Z]/.test(p)) score++;

if(/[a-z]/.test(p)) score++;

if(/[0-9]/.test(p)) score++;

if(/[^A-Za-z0-9]/.test(p)) score++;

let persen=score*20;

let bar=document.getElementById("bar");

bar.style.width=persen+"%";

let status=document.getElementById("status");

if(score<=2){

bar.className="progress-bar bg-danger";

status.innerHTML="Lemah";

}else if(score<=4){

bar.className="progress-bar bg-warning";

status.innerHTML="Sedang";

}else{

bar.className="progress-bar bg-success";

status.innerHTML="Sangat Kuat";

}

});

}
function generatePassword(){

let chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*";

let pass="";

for(let i=0;i<16;i++){

pass+=chars.charAt(Math.floor(Math.random()*chars.length));

}

document.getElementById("hasil").value=pass;

}
function showFakeLogin(){

document.getElementById("fakeLogin").style.display="block";

}

function phishingWarning(){

document.getElementById("warning").innerHTML=`

<div class="alert alert-danger mt-4">

<h3>⚠ Anda Terjebak Phishing!</h3>

<p>

Website ini hanya simulasi.

Jangan pernah memasukkan username maupun password
ke website yang berasal dari link email atau WhatsApp.

</p>

</div>

`;

}
function nilaiQuiz(){

let score=0;

let soal=document.querySelectorAll("input[type=radio]:checked");

soal.forEach(function(j){

score+=parseInt(j.value);

});

let nilai=Math.round(score/3*100);

let warna="danger";
let status="Perlu Belajar Lagi";

if(nilai>=80){

warna="success";
status="Sangat Baik";

}else if(nilai>=60){

warna="warning";
status="Cukup";

}

document.getElementById("hasilQuiz").innerHTML=`

<div class="alert alert-${warna} mt-4">

<h3>Nilai : ${nilai}</h3>

<h4>${status}</h4>

</div>

`;
function darkMode(){

document.body.classList.toggle("dark");

localStorage.setItem(
"dark",
document.body.classList.contains("dark")
);

}

if(localStorage.getItem("dark")=="true"){

document.body.classList.add("dark");
if(nilai>=80){

document.getElementById("hasilQuiz").innerHTML+=`

<a
href="/sertifikat"
class="btn btn-success mt-3">

Download Sertifikat

</a>

`;

}
}
}
function darkMode() {
    document.body.classList.toggle("dark");

    localStorage.setItem(
        "dark",
        document.body.classList.contains("dark")
    );
}

if (localStorage.getItem("dark") === "true") {
    document.body.classList.add("dark");
}