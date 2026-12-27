CREATE TABLE entries (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    owner text NOT NULL,
    start_at timestamptz NOT NULL,
    minutes integer NOT NULL CHECK (minutes > 0)
);

CREATE INDEX entries_owner_start_idx ON entries (owner, start_at);
