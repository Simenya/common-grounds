(function(){var d=document;d.documentElement.classList.add("js");
var b=d.getElementById("menu-btn"),n=d.getElementById("main-nav");
if(b&&n){b.addEventListener("click",function(){var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o)});}
var els=d.querySelectorAll(".rv");
if("IntersectionObserver" in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.12});els.forEach(function(e){io.observe(e)})}else{els.forEach(function(e){e.classList.add("in")})}
var toggles=d.querySelectorAll(".bio-toggle");
toggles.forEach(function(toggle){toggle.addEventListener("click",function(){
var targetId=toggle.getAttribute("aria-controls");
var bio=targetId?d.getElementById(targetId):toggle.parentElement.querySelector(".bio");
if(!bio){return}
var expanded=bio.getAttribute("data-expanded")==="true";
bio.setAttribute("data-expanded",expanded?"false":"true");
toggle.setAttribute("aria-expanded",expanded?"false":"true");
toggle.textContent=expanded?"Read more":"Read less"
})});
var f=d.getElementById("enquiry");
if(f){f.addEventListener("submit",function(e){e.preventDefault();var g=function(k){return f.elements[k].value};
var body="Name: "+g("name")+"\nOrganisation: "+g("org")+"\nI am a: "+g("who")+"\n\n"+g("msg");
location.href="mailto:bamadei@gmail.com,peter.Nzabanita@gmail.com?subject="+encodeURIComponent("CGSC enquiry from "+g("name"))+"&body="+encodeURIComponent(body);
var s=d.getElementById("fs");if(s){s.hidden=false;s.textContent="Opening your email app with your message. If nothing opens, write to bamadei@gmail.com or peter.Nzabanita@gmail.com."}})}
})();
