/* idiot-index: static cover (graph drawn in wet sand). No water over or around it (Ani, 5 Dec): no feathered mask, no water overlay. */
(function () {
  var f = document.querySelector(".cover");
  if (!f) return;
  f.style.webkitMaskImage = "none"; f.style.maskImage = "none"; f.style.borderRadius = "6px";
  var w = f.querySelector(".cover-water"); if (w) w.style.display = "none";
})();
