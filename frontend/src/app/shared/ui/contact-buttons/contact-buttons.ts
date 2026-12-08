import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';

import { ContactService } from '../../../core/contact/contact.service';

@Component({
  selector: 'app-contact-buttons',
  templateUrl: './contact-buttons.html',
  styleUrl: './contact-buttons.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ContactButtons {
  protected readonly links = inject(ContactService).links;

  /** "on-dark" pentru fundaluri închise (secțiunea de contact). */
  readonly variant = input<'default' | 'on-dark'>('default');
}
