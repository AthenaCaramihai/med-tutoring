import { ChangeDetectionStrategy, Component } from '@angular/core';

import { AuthButton } from '../../shared/ui/auth-button/auth-button';

@Component({
  selector: 'app-site-header',
  imports: [AuthButton],
  templateUrl: './site-header.html',
  styleUrl: './site-header.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class SiteHeader {}
