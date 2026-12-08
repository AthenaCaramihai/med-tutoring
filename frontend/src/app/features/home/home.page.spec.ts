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

  it('afișează un singur titlu principal', async () => {
    const { fixture, http } = setup();
    http.expectOne('/api/v1/contact').flush(null, { status: 500, statusText: 'Error' });
    await fixture.whenStable();

    const headings = fixture.nativeElement.querySelectorAll('h1');
    expect(headings.length).toBe(1);
    expect(headings[0].textContent).toContain('Chimie pe înțelesul tău');
  });

  it('face o singură cerere pentru contact și afișează butoanele WhatsApp și SMS', async () => {
    const { fixture, http } = setup();

    // expectOne eșuează dacă ar exista două cereri (hero + secțiunea de contact)
    http.expectOne('/api/v1/contact').flush({
      whatsappUrl: 'https://wa.me/40712345678?text=Salut',
      smsUrl: 'sms:+40712345678?body=Salut',
    });
    await fixture.whenStable();

    const whatsapp = fixture.nativeElement.querySelectorAll('a[href^="https://wa.me/"]');
    const sms = fixture.nativeElement.querySelectorAll('a[href^="sms:"]');
    expect(whatsapp.length).toBe(2); // hero + contact
    expect(sms.length).toBe(2);
  });

  it('arată un mesaj, nu butoane stricate, dacă backend-ul nu răspunde', async () => {
    const { fixture, http } = setup();

    http.expectOne('/api/v1/contact').flush(null, { status: 503, statusText: 'Unavailable' });
    await fixture.whenStable();

    const root: HTMLElement = fixture.nativeElement;
    expect(root.querySelectorAll('a[href^="https://wa.me/"]').length).toBe(0);
    expect(root.textContent).toContain('Momentan nu putem afișa datele de contact');
  });
});
