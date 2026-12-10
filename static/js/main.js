(() => {
  const input = document.getElementById('fileInput');
  const dropzone = document.getElementById('dropzone');
  const browse = document.getElementById('browseButton');
  const list = document.getElementById('fileList');
  const count = document.getElementById('fileCount');
  const total = document.getElementById('totalSize');
  const badge = document.getElementById('countBadge');
  const organize = document.getElementById('organizeButton');
  const clear = document.getElementById('clearButton');
  const status = document.getElementById('statusMessage');
  let files = [];

  const bytes = n => n < 1024 ? `${n} B` : n < 1048576 ? `${(n/1024).toFixed(1)} KB` : `${(n/1048576).toFixed(2)} MB`;
  const safeText = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  function showStatus(message, error = false) {
    status.textContent = message;
    status.classList.toggle('error', error);
  }

  function render() {
    const totalBytes = files.reduce((sum, f) => sum + f.size, 0);
    count.textContent = files.length;
    total.textContent = bytes(totalBytes);
    badge.textContent = `${files.length} FILE${files.length === 1 ? '' : 'S'}`;
    organize.disabled = files.length === 0;
    clear.disabled = files.length === 0;
    if (!files.length) {
      list.innerHTML = '<div class="empty-state"><div class="empty-icon"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.5h8l4 4V20a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4.5a1 1 0 0 1 1-1z"/><path d="M14 3.5v5h5M8 13h8M8 16.5h6"/></svg></div><strong>No files added yet</strong><span>Your selected JPG files will appear here.</span></div>';
      return;
    }
    list.innerHTML = files.map((file, index) => `<div class="file-row"><div class="file-type">JPG</div><div class="file-details"><strong title="${safeText(file.name)}">${safeText(file.name)}</strong><small>${bytes(file.size)}</small></div><button class="remove-file" type="button" data-index="${index}" aria-label="Remove ${safeText(file.name)}">×</button></div>`).join('');
    list.querySelectorAll('.remove-file').forEach(button => button.addEventListener('click', () => {
      files.splice(Number(button.dataset.index), 1); render(); showStatus('File removed from selection.');
    }));
  }

  function addFiles(fileList) {
    let added = 0, rejected = 0;
    for (const file of fileList) {
      if (!file.name.toLowerCase().endsWith('.jpg') && file.type !== 'image/jpeg') { rejected++; continue; }
      if (files.some(existing => existing.name === file.name && existing.size === file.size && existing.lastModified === file.lastModified)) continue;
      files.push(file); added++;
    }
    render();
    if (rejected) showStatus(`${added} JPG file(s) added. ${rejected} non-JPG file(s) ignored.`, true);
    else if (added) showStatus(`${added} JPG file(s) added successfully.`);
    else showStatus('No new JPG files were added.', true);
    input.value = '';
  }

  browse.addEventListener('click', e => { e.stopPropagation(); input.click(); });
  dropzone.addEventListener('click', e => { if (e.target !== browse) input.click(); });
  dropzone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } });
  input.addEventListener('change', () => addFiles(input.files));
  ['dragenter','dragover'].forEach(type => dropzone.addEventListener(type, e => { e.preventDefault(); dropzone.classList.add('dragover'); }));
  ['dragleave','drop'].forEach(type => dropzone.addEventListener(type, e => { e.preventDefault(); dropzone.classList.remove('dragover'); }));
  dropzone.addEventListener('drop', e => addFiles(e.dataTransfer.files));
  clear.addEventListener('click', () => { files = []; render(); showStatus('Selection cleared.'); });

  organize.addEventListener('click', async () => {
    if (!files.length) return;
    organize.disabled = true;
    organize.querySelector('span').textContent = 'Preparing your ZIP…';
    showStatus('Uploading selected JPG files and preparing the organized folder…');
    try {
      const body = new FormData();
      files.forEach(file => body.append('files', file, file.name));
      const response = await fetch('/api/organize', { method: 'POST', body });
      if (!response.ok) {
        const data = await response.json().catch(() => ({}));
        throw new Error(data.error || `Request failed (${response.status}).`);
      }
      const blob = await response.blob();
      const url = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url; link.download = 'organized-jpg-files.zip';
      document.body.appendChild(link); link.click(); link.remove();
      URL.revokeObjectURL(url);
      showStatus('Your organized JPG folder is ready. The ZIP download has started.');
    } catch (error) {
      showStatus(error.message || 'Could not organize the selected files.', true);
    } finally {
      organize.disabled = files.length === 0;
      organize.querySelector('span').textContent = 'Organize & Download ZIP';
    }
  });
  render();
})();
