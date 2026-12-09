import {loadFont} from '@remotion/fonts';
import {staticFile} from 'remotion';

// Fonts are vendored in public/fonts (SIL Open Font License, from @fontsource) so renders
// never depend on Google Fonts being reachable.
export const TITLE = 'Space Grotesk';
export const MONO = 'JetBrains Mono';

for (const w of ['400', '500', '700']) {
  loadFont({family: TITLE, url: staticFile(`fonts/space-grotesk-latin-${w}-normal.woff2`), weight: w});
}
for (const w of ['400', '700']) {
  loadFont({family: MONO, url: staticFile(`fonts/jetbrains-mono-latin-${w}-normal.woff2`), weight: w});
}
