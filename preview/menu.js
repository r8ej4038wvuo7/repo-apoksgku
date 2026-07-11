const dialogs = new Map(
  [...document.querySelectorAll("dialog")].map((dialog) => [dialog.id, dialog]),
);

document.querySelectorAll("[data-dialog]").forEach((button) => {
  button.addEventListener("click", () => {
    const dialog = dialogs.get(button.dataset.dialog);
    dialog?.showModal();
  });
});

document.querySelectorAll("[data-close]").forEach((button) => {
  button.addEventListener("click", () => {
    button.closest("dialog")?.close();
  });
});

document.querySelectorAll("dialog").forEach((dialog) => {
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) {
      dialog.close();
    }
  });
});

const reduceMotion = document.querySelector("#reduce-motion");

reduceMotion?.addEventListener("change", () => {
  document.documentElement.classList.toggle("reduce-motion", reduceMotion.checked);
});
