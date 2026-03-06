CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE users (
    id UUID NOT NULL,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT now(),
    CONSTRAINT users_pkey PRIMARY KEY (id),
    CONSTRAINT users_username_key UNIQUE (username),
    CONSTRAINT users_email_key UNIQUE (email)
);

CREATE TABLE books (
    id UUID NOT NULL,
    title VARCHAR(150) NOT NULL,
    author VARCHAR(100),
    published_year INTEGER,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT now(),
    CONSTRAINT books_pkey PRIMARY KEY (id)
);

CREATE TABLE quotes (
    id UUID NOT NULL,
    content TEXT NOT NULL,
    user_id UUID NOT NULL,
    book_id UUID,
    created_at TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT now(),
    CONSTRAINT quotes_pkey PRIMARY KEY (id),
    CONSTRAINT fk_quotes_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE,
    CONSTRAINT fk_quotes_book
        FOREIGN KEY (book_id)
        REFERENCES books(id)
        ON DELETE SET NULL
);

INSERT INTO books VALUES ('eadae653-ed6f-4e18-b0d5-b1b39627d4ea', 'Supercommunicators', 'Charles Duhigg', 2024, '2026-01-31 13:48:45.091632');
INSERT INTO books VALUES ('6cbf00a9-00de-4e4e-8ce1-1db36cba1da9', 'The River of Doubt', 'Candice Millard', NULL, '2026-02-07 07:31:58.708176');
INSERT INTO books VALUES ('f3b3cdd6-528f-47e7-8f1f-29e368f644d1', 'Mastery', 'Robert Greene', NULL, '2026-02-07 07:31:58.708176');
INSERT INTO books VALUES ('37631cc4-6dce-451f-8bd1-3e0c5679a019', 'DotCom Secrets', 'Russell Brunson', NULL, '2026-02-07 07:31:58.708176');
INSERT INTO books VALUES ('5dbbab21-fe1d-429a-8f2b-42d68f745b99', 'Meditations', 'Marcus Aurelius', NULL, '2026-02-07 07:31:58.708176');
INSERT INTO books VALUES ('4ebf0b94-8383-44b3-af09-fc8c5f50c59b', 'Man''s Search for Meaning', 'Viktor E. Frankl', NULL, '2026-02-07 07:31:58.708176');

INSERT INTO users VALUES ('2698e64c-782e-431c-9e4d-dcf7ac6a69ce', 'ingenierosinvidasocial', 'ingenierosinvidasocial@quoteschest.dev', '2026-02-07 07:31:50.348548');
INSERT INTO users VALUES ('20587249-08f6-46bc-ae92-a807280c67c4', 'nomeacuerdodeloqueleo', 'nomeacuerdodeloqueleo@quoteschest.dev', '2026-02-07 07:31:50.348548');
INSERT INTO users VALUES ('27f63ccd-85ae-48e0-ab5c-5f36880431e8', 'alejodev', 'alejodev@email.com', '2026-01-31 13:45:50.022187');

INSERT INTO quotes VALUES ('2856c494-c59d-45d4-9e94-b51fd15276bf', 'A deep question asks about someone''s values, beliefs, judgments, or experiences—rather than just facts.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', 'eadae653-ed6f-4e18-b0d5-b1b39627d4ea', '2026-01-31 13:57:18.093938');
INSERT INTO quotes VALUES ('d5bf9981-c3af-4bd8-bdd5-751c14d674d1', 'The wilderness was vast, unforgiving, and utterly indifferent to human ambition.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '6cbf00a9-00de-4e4e-8ce1-1db36cba1da9', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('31755589-6cf3-4cbf-a1d3-27461580f107', 'Courage was not the absence of fear, but the resolve to move forward despite it.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '6cbf00a9-00de-4e4e-8ce1-1db36cba1da9', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('5dbccf82-f0d4-4a31-8a95-0e329db0c445', 'The future belongs to those who learn more skills and combine them in creative ways.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', 'f3b3cdd6-528f-47e7-8f1f-29e368f644d1', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('9e8e68b7-31db-4cea-8fe6-b4f68cefe4f7', 'Your level of success is determined by your ability to work deeply and persistently.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', 'f3b3cdd6-528f-47e7-8f1f-29e368f644d1', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('4dbc04ee-5e50-4d24-a750-6574a17d1ea7', 'People do not buy products, they buy better versions of themselves.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '37631cc4-6dce-451f-8bd1-3e0c5679a019', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('046b247c-c631-47ed-8b0a-02a8795c04a5', 'The goal is not traffic, the goal is conversion.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '37631cc4-6dce-451f-8bd1-3e0c5679a019', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('cc6fa34f-e982-4a04-8f07-21e85dde2cd6', 'You have power over your mind — not outside events. Realize this, and you will find strength.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '5dbbab21-fe1d-429a-8f2b-42d68f745b99', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('b502d41e-dc4b-4779-a30e-e02f36f27759', 'Waste no more time arguing what a good man should be. Be one.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '5dbbab21-fe1d-429a-8f2b-42d68f745b99', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('456fa6ee-6c68-43fb-b0b8-bf45f01301ad', 'If it is not right, do not do it. If it is not true, do not say it.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '5dbbab21-fe1d-429a-8f2b-42d68f745b99', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('def13f54-3047-49f8-9d74-a5d811a789ac', 'Those who have a why to live can bear almost any how.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '4ebf0b94-8383-44b3-af09-fc8c5f50c59b', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('f248c071-e149-48ec-b3fa-3e9a9048eab3', 'Everything can be taken from a man but one thing: the last of the human freedoms.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '4ebf0b94-8383-44b3-af09-fc8c5f50c59b', '2026-02-07 07:32:02.519601');
INSERT INTO quotes VALUES ('bb239afe-3be1-422e-a804-9a4f272f0ab2', 'When we are no longer able to change a situation, we are challenged to change ourselves.', '27f63ccd-85ae-48e0-ab5c-5f36880431e8', '4ebf0b94-8383-44b3-af09-fc8c5f50c59b', '2026-02-07 07:32:02.519601');
