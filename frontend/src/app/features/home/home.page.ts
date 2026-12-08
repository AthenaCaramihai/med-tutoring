import { ChangeDetectionStrategy, Component } from '@angular/core';

import { ContactButtons } from '../../shared/ui/contact-buttons/contact-buttons';
import { ABOUT_FACTS, FEATURES, HIGHLIGHTS, STEPS } from './home.content';

@Component({
  selector: 'app-home-page',
  imports: [ContactButtons],
  templateUrl: './home.page.html',
  styleUrl: './home.page.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class HomePage {
  protected readonly highlights = HIGHLIGHTS;
  protected readonly aboutFacts = ABOUT_FACTS;
  protected readonly steps = STEPS;
  protected readonly features = FEATURES;
}
