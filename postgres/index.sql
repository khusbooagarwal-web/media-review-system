CREATE INDEX IF NOT EXISTS idx_media_title
ON media(title);

CREATE INDEX IF NOT EXISTS idx_reviews_media
ON reviews(media_id);

CREATE INDEX IF NOT EXISTS idx_reviews_user
ON reviews(user_id);

CREATE INDEX IF NOT EXISTS idx_favorites_media
ON favorites(media_id);

CREATE INDEX IF NOT EXISTS idx_notifications_user
ON notifications(user_id);