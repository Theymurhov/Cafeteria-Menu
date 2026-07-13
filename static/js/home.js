const cards = document.querySelectorAll(".card");

const modal = document.getElementById("foodModal");

const closeBtn = document.querySelector(".close-btn");

const modalImage = document.getElementById("modalImage");
const modalName = document.getElementById("modalName");
const modalCategory = document.getElementById("modalCategory");
const modalPrice = document.getElementById("modalPrice");
const modalDescription = document.getElementById("modalDescription");

const noProducts = document.querySelector("#noProducts");


cards.forEach(card => {

    card.addEventListener("click", () => {

        modal.style.display = "flex";

        modalImage.src = card.dataset.image;

        modalName.textContent = card.dataset.name;

        modalCategory.textContent = card.dataset.category;

        modalPrice.textContent = card.dataset.price;

        modalDescription.textContent = card.dataset.description;

    });

});

if(closeBtn) {

    closeBtn.addEventListener("click", () => {
        modal.style.display = "none";
    });


}

if(modal){

    modal.addEventListener("click", (event) => {

        if(event.target === modal){
    
            modal.style.display = "none";
    
        }
    
    });


}


document.addEventListener("keydown",(event)=>{

    if(modal && event.key==="Escape"){

        modal.style.display="none";

    }

});



const searchInput = document.getElementById("searchInput");


if (searchInput) {

    searchInput.addEventListener("keyup", () => {

        const searchValue = searchInput.value.toLowerCase();

        let visibleCards = 0;

        cards.forEach(card => {

            const foodName = card.dataset.name.toLowerCase();

            if (foodName.includes(searchValue)) {

                card.style.display = "block";
                visibleCards++;

            } else {

                card.style.display = "none";

            }

        });

        if (visibleCards === 0) {

            noProducts.style.display = "block";

        } else {

            noProducts.style.display = "none";

        }

    });

}






