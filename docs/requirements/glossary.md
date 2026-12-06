# Glossary (ubiquitous language)

Use these exact terms in code, API, UI copy and docs. Romanian UI term in parentheses.

| Term | Meaning | Notes |
|---|---|---|
| **Admin** (Profesor) | The tutor; the only privileged user | One per deployment |
| **Student** (Elev) | A registered learner | Has exactly one **Grade** |
| **Guest** (Vizitator) | Unauthenticated visitor | Sees public pages only |
| **Grade** (Clasa) | School year 9, 10, 11 or 12 | Value object `Grade` |
| **Document** (Document) | A file plus metadata, uploaded by the admin | PDF, image or DOCX |
| **Audience** (Destinatar) | Who may see a document: one or more grades, or one student | Set at publish time |
| **Class document** (Document pentru clasă) | Document whose audience is a grade | |
| **Personal document** (Document personal) | Document whose audience is one student | Shown as "Doar pentru tine" |
| **Publish** (Publică) | Make a document visible to its audience | Raises `DocumentPublished` |
| **Scan** (Scanează) | Capture a paper document with the camera and upload it | Optional OCR later |
| **Tutoring session** (Ședință) | An online lesson in a virtual room | |
| **Room** (Sala online) | The embedded meeting space of a session | |
| **Review** (Review) | A student's star rating and comment | Hidden until approved |
| **Rating** (Stele) | Integer 1 to 5 | Value object `StarRating` |
| **Moderation** (Moderare) | Admin approves or hides a review | |
| **Contact template** (Mesaj prestabilit) | Prefilled text for WhatsApp/SMS links | Configurable |
| **Lesson topic** (Lecție) | Public description of a chemistry topic area (inorganic, organic) | Not a file, not a session |
