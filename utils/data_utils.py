def create_posts(db, post_data, count):
    for i in range(1, count + 1):
        db.add_post(
            {
                "title": f"D2 {post_data['title']}{i}",
                "content": f"D2 {post_data['content']}{i}",
                "status": f"{post_data['status']}",
            }
        )
