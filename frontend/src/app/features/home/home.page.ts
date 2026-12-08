import { ChangeDetectionStrategy, Component } from '@angular/core';

import { ContactButtons } from '../../shared/ui/contact-buttons/contact-buttons';

import { SiteHeader } from '../../layout/site-header/site-header';
@Component({
  selector: 'app-home-page',
  imports: [ContactButtons, SiteHeader],
  templateUrl: './home.page.html',
  styleUrl: './home.page.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class HomePage {}
