import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { catchError, of } from 'rxjs';

export interface ContactLinks {
  whatsappUrl: string;
  smsUrl: string;
}

/**
 * Linkurile de contact vin de la backend (GET /api/v1/contact).
 * Valoarea semnalului: undefined = se încarcă, null = eroare, obiect = gata.
 * Cererea se face o singură dată, indiferent câte componente citesc semnalul.
 */
@Injectable({ providedIn: 'root' })
export class ContactService {
  private readonly http = inject(HttpClient);

  readonly links = toSignal<ContactLinks | null | undefined>(
    this.http.get<ContactLinks>('/api/v1/contact').pipe(catchError(() => of(null))),
    { initialValue: undefined },
  );
}
