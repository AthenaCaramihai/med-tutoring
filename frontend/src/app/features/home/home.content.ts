// Textele paginii principale. Le ții separat de șablon ca să le poți edita fără să atingi HTML-ul.

export const HIGHLIGHTS: readonly string[] = [
  'Materiale pe clasă și materiale doar pentru tine',
  'Lecții online direct din site, fără aplicații în plus',
  'Pentru elevi de liceu și candidați la medicină',
];

// TODO: înlocuiește cu datele tale reale. Nu publica textele între [paranteze].
export const ABOUT_FACTS: readonly string[] = [
  '[Studii și pregătire]',
  '[Ani de experiență la clasă și în meditații]',
  '[Rezultate ale elevilor, doar cu acordul lor]',
];

export interface Step {
  title: string;
  description: string;
}

export const STEPS: readonly Step[] = [
  {
    title: 'Discuție și evaluare',
    description: 'Aflu nivelul tău, clasa și obiectivul: nota la clasă sau admiterea la medicină.',
  },
  {
    title: 'Plan pe obiective',
    description:
      'Stabilim ce capitole lucrăm și în ce ordine, cu un ritm care se potrivește programului tău.',
  },
  {
    title: 'Lecții cu exerciții',
    description:
      'Teorie scurtă, apoi probleme rezolvate împreună, de la simplu la nivel de examen.',
  },
  {
    title: 'Materiale și feedback',
    description:
      'Primești fișe și teme în contul tău și vezi ce ai de repetat până la următoarea lecție.',
  },
];

export interface Feature {
  title: string;
  description: string;
  /** Atributul `d` al unui path SVG (viewBox 24x24, desen cu linie). */
  iconPath: string;
}

export const FEATURES: readonly Feature[] = [
  {
    title: 'Lecții online în site',
    description:
      'Intri în sala de meditații din contul tău, cu video, microfon, ecran partajat și chat.',
    iconPath: 'M3 7h12v10H3zM15 11l6-4v10l-6-4',
  },
  {
    title: 'Materiale pentru clasa ta',
    description:
      'Elevii din clasa a 12-a văd documentele pentru clasa a 12-a, și așa mai departe.',
    iconPath:
      'M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5zM14 3v5h5M9 13h6M9 17h6',
  },
  {
    title: 'Materiale doar pentru tine',
    description: 'Poți primi fișe pregătite individual, vizibile numai în contul tău.',
    iconPath: 'M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4',
  },
];
