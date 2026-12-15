import { useEffect } from 'react';
import { createRoot } from 'react-dom/client';
import parse from 'html-react-parser';
import experienceShell from './experience-shell.html?raw';

/**
 * React mounts the experience shell before the existing WebGL runtime starts.
 * The runtime owns its canvas, controls, and animation loop, so React never
 * reconciles those DOM nodes while Three.js is drawing into them.
 */
function Experience() {
  useEffect(() => {
    let active = true;
    const runtimeUrl = new URL('/assets/main-CstO9r5j.js', document.baseURI).href;

    import(/* @vite-ignore */ runtimeUrl).catch((error) => {
      if (active) console.error('Unable to start the WebGL experience.', error);
    });

    return () => {
      active = false;
    };
  }, []);

  const page = parse(experienceShell, {
    replace(node) {
      if (node.type === 'tag' && node.name === 'img' && node.attribs.onerror) {
        return (
          <img
            src={node.attribs.src}
            alt={node.attribs.alt ?? ''}
            onError={(event) => event.currentTarget.remove()}
          />
        );
      }
    },
  });

  return (
    <div
      id="experience-shell"
      style={{ display: 'contents' }}
    >
      {page}
    </div>
  );
}

createRoot(document.getElementById('root')).render(<Experience />);
