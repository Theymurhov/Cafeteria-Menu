const toast = document.querySelector(".toast-message");

if (toast){

    setTimeout(() => {

        toast.style.transition = "0.5s";

        toast.style.opacity = "0";

        toast.style.transform = "translateX(100%)";

        setTimeout(() => {

            toast.remove();

        },500);

    },3000);

}
