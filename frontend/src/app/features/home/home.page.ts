import { ChangeDetectionStrategy, Component } from '@angular/core';

import { ContactButtons } from '../../shared/ui/contact-buttons/contact-buttons';

@Component({
  selector: 'app-home-page',
  imports: [ContactButtons],
  templateUrl: './home.page.html',
  styleUrl: './home.page.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class HomePage {}
