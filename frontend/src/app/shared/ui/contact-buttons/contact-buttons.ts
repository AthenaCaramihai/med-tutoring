import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';

import { RO } from '../../../../i18n/ro';
import { ContactService } from '../../../core/contact/contact.service';

@Component({
  selector: 'app-contact-buttons',
  templateUrl: './contact-buttons.html',
  styleUrl: './contact-buttons.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ContactButtons {
  protected readonly links = inject(ContactService).links;
  protected readonly copy = RO.contactButtons;
  readonly variant = input<'default' | 'on-dark'>('default');
}
