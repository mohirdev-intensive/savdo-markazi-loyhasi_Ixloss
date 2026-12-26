// Floor map: without this script every zone is a plain link to the store card.
// With it, a click shows the store in the popup under the map instead.
(function () {
  var popup = document.getElementById("map-popup");
  var text = document.getElementById("popup-text");
  var zones = document.querySelectorAll(".floor-map .zone");
  if (!popup || !text || !zones.length) return;

  function add(parent, tag, content, className) {
    var el = document.createElement(tag);
    el.textContent = content;  // textContent, never innerHTML: names come from admins
    if (className) el.className = className;
    parent.appendChild(el);
    return el;
  }

  zones.forEach(function (zone) {
    zone.addEventListener("click", function (event) {
      event.preventDefault();
      zones.forEach(function (z) { z.classList.remove("is-selected"); });
      var marker = document.querySelector(".floor-map .marker");
      if (marker) marker.remove();
      zone.classList.add("is-selected");

      popup.replaceChildren();
      add(popup, "h2", zone.dataset.name);
      if (zone.dataset.categories) add(popup, "p", zone.dataset.categories, "muted");
      add(popup, "p", text.dataset.where.replace("__WHERE__", zone.dataset.where));
      var link = add(popup, "a", text.dataset.open, "btn");
      link.href = zone.getAttribute("href");
      popup.hidden = false;
      popup.scrollIntoView({ block: "nearest", behavior: "smooth" });
    });
  });
})();
