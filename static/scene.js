// The drawing on the front page: it moves by itself, rests when it is out of sight, and one button stops it.
// Nothing is stored and nothing is sent.
(function () {
    var front = document.querySelector(".front"), button = document.querySelector("[data-scene]");
    if (!front || !button) return;
    var paused = false, away = false;
    function show() { front.classList.toggle("still", paused || away); }
    button.addEventListener("click", function () {
        paused = !paused;
        button.textContent = paused ? button.dataset.play : button.dataset.pause;
        show();
    });
    if ("IntersectionObserver" in window)
        new IntersectionObserver(function (e) { away = !e[0].isIntersecting; show(); }).observe(front);
})();
