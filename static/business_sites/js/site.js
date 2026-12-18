(() => {
  const hero = document.querySelector(".hero[data-picker]");
  hero?.addEventListener("pick", (event) => { hero.dataset.pet = event.detail; });
})();
