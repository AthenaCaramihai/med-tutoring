import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { TestBed } from '@angular/core/testing';

import { HomePage } from './home.page';

describe('HomePage', () => {
  function setup() {
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting()],
    });
    const fixture = TestBed.createComponent(HomePage);
    const http = TestBed.inject(HttpTestingController);
    return { fixture, http };
  }

  it('does not render bundled descriptions before admin content exists', async () => {
    const { fixture, http } = setup();
    http.expectOne('/api/v1/contact').flush(null, { status: 500, statusText: 'Error' });
    await fixture.whenStable();

    const root: HTMLElement = fixture.nativeElement;
    expect(root.querySelector('h1')).toBeNull();
    expect(root.querySelector('.hero, .about, .how, .cta')).toBeNull();
  });

  it('makes one contact request and displays WhatsApp and SMS links', async () => {
    const { fixture, http } = setup();

    // expectOne fails if the component creates duplicate requests.
    http.expectOne('/api/v1/contact').flush({
      whatsappUrl: 'https://wa.me/40712345678?text=Salut',
      smsUrl: 'sms:+40712345678?body=Salut',
    });
    await fixture.whenStable();

    const whatsapp = fixture.nativeElement.querySelectorAll('a[href^="https://wa.me/"]');
    const sms = fixture.nativeElement.querySelectorAll('a[href^="sms:"]');
    expect(whatsapp.length).toBe(1);
    expect(sms.length).toBe(1);
  });

  it('shows an unavailable message instead of broken links when the backend fails', async () => {
    const { fixture, http } = setup();

    http.expectOne('/api/v1/contact').flush(null, { status: 503, statusText: 'Unavailable' });
    await fixture.whenStable();

    const root: HTMLElement = fixture.nativeElement;
    expect(root.querySelectorAll('a[href^="https://wa.me/"]').length).toBe(0);
    expect(root.textContent).toContain('Momentan nu putem afișa datele de contact');
  });
});
