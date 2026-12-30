/* Copyright 2026 Freddie Sparrow Limited
   Licensed under the Apache License, Version 2.0. See LICENSE.
   SPDX-License-Identifier: Apache-2.0 */
/* Adapted from Student CV Maker for T-Lessons. Changes: browser storage removed, wording
   and example changed for T Level students, and a prompt before leaving with unsaved work.
   No network requests. The CV is held in page memory and is never saved by this script,
   except in files the person chooses to download. If you change this, check the privacy
   statements in tools/cv-builder.inc, tools/pages/privacy.inc and tools/pages/cookies.inc. */
(function () {
  "use strict";
  var MAX_FILE = 200000;  /* bytes in a backup file */
  var MAX_ENTRIES = 50;   /* experience entries, and the same number of courses */
  var form = document.getElementById("cv-form");
  if (!form) return;

  var paper = document.getElementById("paper");
  var statusEl = document.getElementById("status");

  function blank() {
    return {
      template: "clean",
      name: "", headline: "", email: "", phone: "", location: "", links: "",
      profile: "", skills: "",
      experience: [], education: [], extraTitle: "Interests", extraText: ""
    };
  }
  var cv = blank();

  /* Rebuild saved or loaded data field by field, so a damaged or hand-edited
     file cannot put unexpected values into the page. */
  function clean(data) {
    var out = blank();
    Object.keys(out).forEach(function (k) {
      if (typeof out[k] === "string" && typeof data[k] === "string") out[k] = data[k];
    });
    if (out.template !== "compact") out.template = "clean";
    ["experience", "education"].forEach(function (kind) {
      var props = kind === "experience" ? ["role", "org"] : ["course", "school"];
      (Array.isArray(data[kind]) ? data[kind] : []).slice(0, MAX_ENTRIES).forEach(function (e) {
        if (!e || typeof e !== "object") return;
        var entry = {};
        props.concat("start", "end", "details").forEach(function (p) {
          if (typeof e[p] === "string") entry[p] = e[p];
        });
        out[kind].push(entry);
      });
    });
    return out;
  }

  /* ---------- unsaved work: nothing is stored, so warn before it is lost ---------- */
  var unsaved = false;
  window.addEventListener("beforeunload", function (e) {
    if (unsaved && hasContent()) { e.preventDefault(); e.returnValue = ""; }
  });
  function replace(next) {
    cv = next;
    unsaved = false;
    fillSimple(); buildEntries(); render();
  }
  function hasContent() {
    return FIELDS.some(function (f) { return f !== "extraTitle" && cv[f].trim(); }) ||
      cv.experience.length > 0 || cv.education.length > 0;
  }
  function mayReplace() {
    return !hasContent() || window.confirm("Replace the CV you have open? Download a backup first if you want to keep it.");
  }
  function say(text, bad) {
    statusEl.textContent = text;
    statusEl.className = "status" + (bad ? " bad" : "");
  }

  /* ---------- small DOM helpers (text only: never innerHTML) ---------- */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function lines(s) {
    return String(s || "").split("\n").map(function (l) { return l.replace(/^\s*[-•*]\s*/, "").trim(); }).filter(Boolean);
  }
  function when(a, b) {
    a = (a || "").trim(); b = (b || "").trim();
    if (a && b) return a + " to " + b;
    return a || b || "";
  }

  /* Entries with nothing in them are left out of the page and the text file. */
  function filled(list) {
    return list.filter(function (e) { return Object.keys(e).some(function (p) { return e[p].trim(); }); });
  }

  /* ---------- the paper preview ---------- */
  function section(title) { return el("h2", null, title); }
  function item(top, sub, when_, details) {
    var d = el("div", "item");
    var t = el("div", "item-top");
    t.appendChild(el("span", null, top));
    if (when_) t.appendChild(el("span", "when", when_));
    d.appendChild(t);
    if (sub) d.appendChild(el("p", "sub", sub));
    var ls = lines(details);
    if (ls.length) {
      var ul = el("ul");
      ls.forEach(function (l) { ul.appendChild(el("li", null, l)); });
      d.appendChild(ul);
    }
    return d;
  }
  function render() {
    paper.className = "paper" + (cv.template === "compact" ? " compact" : "");
    paper.textContent = "";
    var name = el("h1", null, cv.name || "Your name");
    if (!cv.name) name.className = "placeholder";
    paper.appendChild(name);
    if (cv.headline) paper.appendChild(el("p", "headline", cv.headline));
    var contact = el("div", "cv-contact");
    [cv.email, cv.phone, cv.location].forEach(function (v) { if (v) contact.appendChild(el("span", null, v)); });
    lines(cv.links).forEach(function (v) { contact.appendChild(el("span", null, v)); });
    if (contact.childNodes.length) paper.appendChild(contact);

    if (cv.profile.trim()) { paper.appendChild(section("Profile")); paper.appendChild(el("p", null, cv.profile.trim())); }
    var exp = filled(cv.experience);
    if (exp.length) {
      paper.appendChild(section("Experience"));
      exp.forEach(function (e) { paper.appendChild(item(e.role || e.org || "", e.role ? e.org : "", when(e.start, e.end), e.details)); });
    }
    var edu = filled(cv.education);
    if (edu.length) {
      paper.appendChild(section("Education"));
      edu.forEach(function (e) { paper.appendChild(item(e.course || e.school || "", e.course ? e.school : "", when(e.start, e.end), e.details)); });
    }
    var skills = cv.skills.split(/[,\n]/).map(function (s) { return s.trim(); }).filter(Boolean);
    if (skills.length) { paper.appendChild(section("Skills")); paper.appendChild(el("p", null, skills.join(", "))); }
    if (cv.extraText.trim()) {
      paper.appendChild(section(cv.extraTitle.trim() || "More"));
      paper.appendChild(el("p", null, cv.extraText.trim()));
    }
    if (!hasContent()) {
      paper.appendChild(el("p", "placeholder", "Fill in the form and your CV appears here."));
    }
  }

  /* ---------- the form ---------- */
  var FIELDS = ["name", "headline", "email", "phone", "location", "links", "profile", "skills", "extraTitle", "extraText"];

  function fillSimple() {
    FIELDS.forEach(function (f) { var n = document.getElementById("f-" + f); if (n) n.value = cv[f] || ""; });
    document.getElementById("f-template").value = cv.template;
  }

  function entryBlock(kind, i, e) {
    var isExp = kind === "experience";
    var box = el("div", "entry");
    box.setAttribute("role", "group");
    box.setAttribute("aria-label", (isExp ? "Experience " : "Education ") + (i + 1));
    function field(label, prop, ta, ph) {
      var id = "e-" + kind + "-" + i + "-" + prop;
      var wrap = document.createElement("div");
      var l = el("label", null, label); l.setAttribute("for", id);
      var inp = document.createElement(ta ? "textarea" : "input");
      inp.id = id; inp.value = e[prop] || "";
      inp.maxLength = ta ? 3000 : 200;
      if (ph) inp.placeholder = ph;
      inp.addEventListener("input", function () { e[prop] = inp.value; changed(); });
      wrap.appendChild(l); wrap.appendChild(inp);
      return wrap;
    }
    box.appendChild(field(isExp ? "Job title, project or role" : "Course or qualification", isExp ? "role" : "course"));
    box.appendChild(field(isExp ? "Employer, college or club" : "School, college or university", isExp ? "org" : "school"));
    var r = el("div", "row");
    r.appendChild(field("Start", "start", false, "e.g. Sep 2024"));
    r.appendChild(field("End", "end", false, "e.g. Jun 2026 or Present"));
    box.appendChild(r);
    box.appendChild(field(isExp ? "What you did (one point per line)" : "Grades or details (one point per line)", "details", true));
    var acts = el("div", "entry-actions");
    [["Move up", -1], ["Move down", 1]].forEach(function (a) {
      var b = el("button", "btn ghost", a[0]); b.type = "button";
      b.addEventListener("click", function () {
        var arr = cv[kind], j = i + a[1];
        if (j < 0 || j >= arr.length) return;
        var t = arr[i]; arr[i] = arr[j]; arr[j] = t; buildEntries(); changed();
        focusEntry(kind, j, ".entry-actions button:nth-child(" + (a[1] < 0 ? 1 : 2) + ")");
      });
      acts.appendChild(b);
    });
    var rm = el("button", "btn ghost", "Remove"); rm.type = "button";
    rm.addEventListener("click", function () { cv[kind].splice(i, 1); buildEntries(); changed(); document.getElementById("add-" + kind).focus(); });
    acts.appendChild(rm);
    box.appendChild(acts);
    return box;
  }
  /* Rebuilding the list removes the focused control, so put the focus back for
     people using a keyboard or screen reader. */
  function focusEntry(kind, i, selector) {
    var n = document.getElementById("list-" + kind).children[i].querySelector(selector);
    if (n) n.focus();
  }
  function buildEntries() {
    ["experience", "education"].forEach(function (kind) {
      var host = document.getElementById("list-" + kind);
      host.textContent = "";
      cv[kind].forEach(function (e, i) { host.appendChild(entryBlock(kind, i, e)); });
    });
  }

  function changed() {
    unsaved = true;
    render();
  }
  function add(kind) {
    if (cv[kind].length >= MAX_ENTRIES) { say("You can add up to " + MAX_ENTRIES + " of these.", true); return; }
    cv[kind].push({}); buildEntries(); changed();
    focusEntry(kind, cv[kind].length - 1, "input");
  }

  FIELDS.forEach(function (f) {
    var n = document.getElementById("f-" + f);
    if (n) n.addEventListener("input", function () { cv[f] = n.value; changed(); });
  });
  document.getElementById("f-template").addEventListener("change", function (e) { cv.template = e.target.value; changed(); });
  document.getElementById("add-experience").addEventListener("click", function () { add("experience"); });
  document.getElementById("add-education").addEventListener("click", function () { add("education"); });

  /* ---------- saving out: all of it happens in this browser ---------- */
  function download(name, type, text) {
    var blob = new Blob([text], { type: type });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 60000);
    return blob.size;
  }
  document.getElementById("do-print").addEventListener("click", function () {
    if (cv.name.trim()) say("Choose “Save as PDF” in the print window to download your CV.", false);
    else say("Your CV has no name on it yet. Add your name, then print it again.", true);
    window.print();
  });
  document.getElementById("do-backup").addEventListener("click", function () {
    var size = download("my-cv-backup.json", "application/json", JSON.stringify(cv, null, 2));
    if (size > MAX_FILE) say("This CV is too long for its backup to be loaded again. Shorten it, then download a new backup.", true);
    else { unsaved = false; say("Backup download started. Check that you have the file before you clear or close this page.", false); }
  });
  document.getElementById("do-text").addEventListener("click", function () {
    var out = [];
    out.push(cv.name || "", cv.headline || "", [cv.email, cv.phone, cv.location].filter(Boolean).join(" | "));
    lines(cv.links).forEach(function (l) { out.push(l); });
    if (cv.profile.trim()) out.push("", "PROFILE", cv.profile.trim());
    var exp = filled(cv.experience), edu = filled(cv.education);
    if (exp.length) {
      out.push("", "EXPERIENCE");
      exp.forEach(function (e) {
        out.push([e.role, e.org].filter(Boolean).join(", ") + (when(e.start, e.end) ? " (" + when(e.start, e.end) + ")" : ""));
        lines(e.details).forEach(function (l) { out.push("- " + l); });
      });
    }
    if (edu.length) {
      out.push("", "EDUCATION");
      edu.forEach(function (e) {
        out.push([e.course, e.school].filter(Boolean).join(", ") + (when(e.start, e.end) ? " (" + when(e.start, e.end) + ")" : ""));
        lines(e.details).forEach(function (l) { out.push("- " + l); });
      });
    }
    if (cv.skills.trim()) out.push("", "SKILLS", cv.skills.trim());
    if (cv.extraText.trim()) out.push("", (cv.extraTitle || "MORE").toUpperCase(), cv.extraText.trim());
    download("my-cv.txt", "text/plain", out.join("\n") + "\n");
    say("Plain-text download started, handy for application forms.", false);
  });
  document.getElementById("do-load").addEventListener("click", function () { document.getElementById("load-file").click(); });
  document.getElementById("load-file").addEventListener("change", function (e) {
    var f = e.target.files && e.target.files[0];
    if (!f) return;
    e.target.value = "";  /* so the same file can be chosen again */
    if (f.size > MAX_FILE) { say("That file is too big to be a CV backup.", true); return; }
    var r = new FileReader();
    r.onload = function () {
      try {
        var data = JSON.parse(String(r.result));
        if (!data || typeof data !== "object" || !Array.isArray(data.experience)) throw new Error("not a backup");
        if (!mayReplace()) return;
        replace(clean(data));
        say("Backup loaded.", false);
      } catch (err) { say("That file is not a CV backup from this page.", true); }
    };
    r.onerror = function () { say("That file could not be read. Try again.", true); };
    r.readAsText(f);
  });
  document.getElementById("do-sample").addEventListener("click", function () {
    if (!mayReplace()) return;
    replace(Object.assign(blank(), {
      name: "Alex Example", headline: "T Level Digital student looking for an industry placement",
      email: "alex@example.com", phone: "07700 900123", location: "Anytown",
      profile: "Second-year T Level student who enjoys explaining technical tasks clearly. Looking for a placement in a support team.",
      experience: [
        { role: "College project: coursework help guide", org: "Example College", start: "Jan 2026", end: "Mar 2026", details: "Wrote a one-page guide to saving coursework and tested it with two classmates\nAdded screenshots where they got stuck" },
        { role: "Volunteer", org: "Example Community Club", start: "Sep 2025", end: "Present", details: "Agreed sorting roles with three other volunteers\nCreated shelf labels so volunteers could find supplies by category" }
      ],
      education: [{ course: "T Level in Digital Support and Security", school: "Example College", start: "Sep 2025", end: "Present", details: "" }],
      skills: "Explaining technical tasks, Teamwork, Testing instructions", extraText: "Football, volunteering, drawing."
    }));
    say("An example CV is loaded. Change anything or press “Clear everything” to start your own.", false);
  });
  document.getElementById("do-clear").addEventListener("click", function () {
    if (hasContent() && !window.confirm("Clear everything? Download a backup first if you want to keep your CV.")) return;
    replace(blank());
    say("The form is empty. Files you downloaded are still on this device.", false);
  });

  form.addEventListener("submit", function (e) { e.preventDefault(); });

  fillSimple(); buildEntries(); render();
})();
