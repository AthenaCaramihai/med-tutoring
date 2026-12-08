import { Routes } from '@angular/router';

import { HomePage } from './features/home/home.page';

import { LoginPage } from './features/auth/login-page/login-page';

export const routes: Routes = [
  { path: '', component: HomePage },
  { path: 'autentificare', component: LoginPage }
];
