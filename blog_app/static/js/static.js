$('#list').click(function(){
$('.sidebar').toggle();
});

document.getElementById('show').addEventListener('click',function(){
   password=document.getElementById('pass')
   if(password.type==='password'){
    password.type='text';
    this.classList.replace('bi-eye-slash','bi-eye')
   }
   else{
    password.type='password'
     this.classList.replace('bi-eye','bi-eye-slash')
   }
})






    