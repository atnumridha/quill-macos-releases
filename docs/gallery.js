const buttons = document.querySelectorAll('.shots button');
const image = document.querySelector('#screen');
const descriptions = {
  dark: 'A C++ file with syntax colors, two tabs and the original dark toolbar in Quill',
  tones: 'Dark Mode preferences with seven preset tones and twelve custom colors',
  printing: 'Print preferences with line numbers, margins, and a page number in the right header',
  editor: 'Quill editing C++ with two tabs, a bookmark, folding controls and a status bar',
  json: 'Quill showing a RemesPath filter, two matching values and the selected name in the original JSON document',
  xmlerrors: 'XML Tools highlights two invalid stock quantities in yellow below lines two and three in Quill',
  columns: 'Column Editor set to insert uppercase hexadecimal numbers with zero padding',
  macros: 'Run a Macro Multiple Times with the current recording set to repeat through the end of the file',
  shortcuts: 'Shortcut Mapper with menu commands, key bindings and categories',
  plugins: 'Plugins Admin showing JSON Tools selected in the list of six native interfaces',
  themes: 'Style Configurator showing the DarkModeDefault theme for C++',
  tabs: 'Tab Bar preferences including vertical, multi-line, pin and close controls'
};
for (const button of buttons) {
  button.addEventListener('click', () => {
    const id = button.dataset.image;
    image.src = 'images/' + id + '.png';
    image.alt = descriptions[id];
    document.querySelector('#zoom').href = image.src;
    for (const b of buttons) b.setAttribute('aria-pressed', String(b === button));
    document.querySelector('figcaption').textContent = button.textContent + ' preview. Select the image to enlarge it.';
  });
}
