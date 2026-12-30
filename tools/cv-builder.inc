<!-- Form adapted from Student CV Maker. Copyright 2026 Freddie Sparrow Limited.
     Licensed under the Apache License, Version 2.0. See LICENSE and NOTICE. Changed for T-Lessons. -->
<div class="no-print cv-head">
  <h1>CV builder</h1>
  <p class="lead">Fill in the form, check the preview, then save your CV as a PDF. No sign-up needed.</p>
  <p>What you type stays in this page. It is not sent to T-Lessons or saved unless you download it. New to CVs? Start with <a href="writing-a-cv.html">Writing your first CV</a>.</p>
  <noscript><p><strong>The CV builder needs JavaScript.</strong> The lesson above works without it.</p></noscript>
</div>
<div class="maker">
  <div class="maker-panel no-print">
    <div class="toolbar">
      <button class="btn" id="do-print" type="button">Print or save as PDF</button>
      <button class="btn ghost" id="do-text" type="button">Save as text</button>
      <button class="btn ghost" id="do-backup" type="button">Download backup</button>
      <button class="btn ghost" id="do-load" type="button">Load backup</button>
      <input id="load-file" type="file" accept="application/json,.json" aria-label="Backup file" hidden>
    </div>
    <p id="status" class="status" role="status" aria-live="polite"></p>

    <form id="cv-form" autocomplete="off">
      <fieldset>
        <legend>About you</legend>
        <label for="f-name">Full name</label><input id="f-name" maxlength="80">
        <label for="f-headline">One line about you</label><input id="f-headline" maxlength="120" placeholder="e.g. T Level student looking for a placement">
        <div class="row">
          <div><label for="f-email">Email</label><input id="f-email" type="email" maxlength="120"></div>
          <div><label for="f-phone">Phone</label><input id="f-phone" type="tel" maxlength="30"></div>
        </div>
        <label for="f-location">Town or city</label><input id="f-location" maxlength="60">
        <label for="f-links">Links (one per line, optional)</label><textarea id="f-links" maxlength="300"></textarea>
        <p class="hint">Only add contact details you are happy for an employer to see. They appear on the CV you print and in any text or backup file you save.</p>
      </fieldset>

      <fieldset>
        <legend>Profile</legend>
        <label for="f-profile">A short summary (2 to 4 sentences)</label>
        <textarea id="f-profile" maxlength="700"></textarea>
      </fieldset>

      <fieldset>
        <legend>Experience</legend>
        <p class="hint">Projects, clubs and volunteering count as well as paid jobs.</p>
        <div id="list-experience"></div>
        <button class="btn ghost" id="add-experience" type="button">Add experience</button>
      </fieldset>

      <fieldset>
        <legend>Education</legend>
        <div id="list-education"></div>
        <button class="btn ghost" id="add-education" type="button">Add education</button>
      </fieldset>

      <fieldset>
        <legend>Skills</legend>
        <label for="f-skills">Skills (separate with commas)</label>
        <textarea id="f-skills" maxlength="400"></textarea>
      </fieldset>

      <fieldset>
        <legend>One more section (optional)</legend>
        <label for="f-extraTitle">Heading</label><input id="f-extraTitle" maxlength="40">
        <label for="f-extraText">Text</label><textarea id="f-extraText" maxlength="500"></textarea>
      </fieldset>

      <fieldset>
        <legend>Layout and saving</legend>
        <label for="f-template">Layout</label>
        <select id="f-template"><option value="clean">Clean</option><option value="compact">Compact (fits more)</option></select>
        <p class="hint">This page does not save your CV, so download a backup before you close it. Your browser may still keep some of what you typed. On a shared computer, press &ldquo;Clear everything&rdquo; when you finish, close the browser and delete any files you downloaded.</p>
      </fieldset>

      <div class="toolbar">
        <button class="btn ghost" id="do-sample" type="button">Show an example CV</button>
        <button class="btn ghost" id="do-clear" type="button">Clear everything</button>
      </div>
    </form>
  </div>

  <div class="paper-wrap"><article id="paper" class="paper" aria-label="Your CV, as it will print"></article></div>
</div>
<p class="small no-print cv-credit">Check your CV before you send it. This page does not check spelling or facts and cannot promise an interview or placement. T-Lessons runs this page. It is adapted from the open-source <a rel="noopener noreferrer" href="https://github.com/freddiesparrowlimited/studentcvmakerpublic">Student CV Maker code</a>, copyright 2026 Freddie Sparrow Limited, under the Apache License 2.0. The company does not operate this page. See the <a href="privacy.html">privacy notice</a>.</p>
