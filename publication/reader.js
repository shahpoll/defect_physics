(() => {
  const nav = document.querySelector(".contents");
  const picker = nav.querySelector(".picker");
  const select = picker.querySelector("select");
  const links = [...nav.querySelectorAll("a")];
  const sections = links.map(a => document.getElementById(a.hash.slice(1)));
  let group;
  for (const li of nav.querySelectorAll("li")) {
    const link = li.querySelector("a");
    if (!link) {
      group = document.createElement("optgroup");
      group.label = li.textContent;
      select.append(group);
    } else {
      group.append(new Option(link.textContent, link.hash));
    }
  }
  picker.hidden = false;
  let current = -1;
  function update() {
    let active = 0;
    sections.forEach((section, i) => {
      if (section.getBoundingClientRect().top <= 116) active = i;
    });
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 3) active = links.length - 1;
    if (active === current) return;
    if (current >= 0) links[current].removeAttribute("aria-current");
    current = active;
    const link = links[active];
    link.setAttribute("aria-current", "location");
    select.value = link.hash;
    if (link.offsetParent && (link.offsetTop < nav.scrollTop + 10 ||
        link.offsetTop + 42 > nav.clientHeight + nav.scrollTop)) {
      nav.scrollTop = Math.max(0, link.offsetTop - nav.clientHeight / 2);
    }
  }
  function reveal() {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!target) return;
    const details = target.closest("details");
    if (details) details.open = true;
    target.scrollIntoView();
    update();
  }
  select.onchange = () => {
    if (select.value === location.hash) reveal();
    else location.hash = select.value;
  };
  addEventListener("scroll", update, { passive: true });
  addEventListener("resize", update);
  addEventListener("hashchange", reveal);
  document.addEventListener("click", e => {
    const a = e.target.closest('a[href^="#"]');
    if (a && a.hash === location.hash && !e.defaultPrevented) reveal();
  });
  const viewer = document.getElementById("viewer");
  const viewport = viewer.querySelector(".viewport");
  const zoom = document.getElementById("zoom");
  const toggle = () => {
    zoom.textContent = viewport.classList.toggle("actual") ? "Fit figure" : "Actual size";
    viewport.scrollTo(0, 0);
  };
  zoom.onclick = toggle;
  document.getElementById("close").onclick = () => viewer.close();
  viewer.addEventListener("click", e => {
    if (e.target === viewer) viewer.close();
  });
  viewer.onclose = () => viewport.replaceChildren();
  document.querySelectorAll("main img").forEach((img, i) => {
    const label = "Figure " + (i + 1);
    const caption = img.closest("figure")?.querySelector("figcaption");
    if (caption) {
      const prefix = document.createElement("b");
      prefix.textContent = label + ". ";
      caption.prepend(prefix);
    }
    let link = img.closest("a");
    if (!link) {
      link = document.createElement("a");
      link.href = img.src;
      img.replaceWith(link);
      link.append(img);
    }
    link.classList.add("expand");
    link.title = "Enlarge " + label.toLowerCase();
    link.addEventListener("click", e => {
      if (!viewer.showModal || e.metaKey || e.ctrlKey) return;
      e.preventDefault();
      const large = img.cloneNode();
      large.onclick = toggle;
      viewport.replaceChildren(large);
      viewport.classList.remove("actual");
      zoom.textContent = "Actual size";
      document.getElementById("figure-name").textContent = label;
      document.getElementById("description").textContent = img.alt;
      viewer.showModal();
    });
  });
  addEventListener("load", () => { reveal(); update(); });
  update();
})();
