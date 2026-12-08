import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink } from '@angular/router';

import { RO } from '../../../../i18n/ro';

@Component({
  selector: 'app-auth-button',
  imports: [RouterLink],
  templateUrl: './auth-button.html',
  styleUrl: './auth-button.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class AuthButton {
  protected readonly label = RO.authButton;
}