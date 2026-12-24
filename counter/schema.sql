CREATE TABLE IF NOT EXISTS hits (
  day TEXT NOT NULL, event TEXT NOT NULL, source TEXT NOT NULL, medium TEXT NOT NULL, campaign TEXT NOT NULL,
  device TEXT NOT NULL, lang TEXT NOT NULL, n INTEGER NOT NULL,
  PRIMARY KEY (day, event, source, medium, campaign, device, lang)
);
