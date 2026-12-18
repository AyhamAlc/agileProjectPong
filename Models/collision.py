import pygame
from Shared.settings import FIELD_SINGLE_PLAYER_RIGHT_WALL_THICKNESS
from Models.ball import ball
from Models.paddle import Paddle
from Models.field import GameField
from Shared.sfx import SFX, sfx

class Collision:
    """
    Collission detection between game objects
    """
    def collision_detection(ball: ball, paddles:dict[str, Paddle] | None) -> None:
        """
        Check for collision between given ball and given paddle.
        
        On collission: ball bounce.

        Args:
            ball(ball): the game ball of current game
            paddles(dict[str, Paddle]): the game paddle(s) of current game
        """
        hit_side = None
        ball_rect = pygame.Rect(
            ball.x - ball.radius,
            ball.y - ball.radius,
            ball.radius * 2,
            ball.radius * 2,
        )
        for side, paddle in paddles.items():
            if paddle.rect.colliderect(ball_rect):
                offset = (ball.y - paddle.rect.centery) / (paddle.rect.height / 2)

                # Make sure the ball is moving towards the paddle before changing its direction, preventing the ball from getting stuck inside the paddle (AKA bounce towards the paddle)
                if 90 < ball.direction < 270:
                    ball.x = paddle.rect.right + ball.radius
                    new_dir = (180 - ball.direction) + offset * 45
                    # Normalize to [-180, 180] and clamp to [-75, 75] so it always goes right
                    new_dir = (new_dir + 180) % 360 - 180
                    ball.direction = max(-75, min(75, new_dir)) % 360
                    sfx.play_sound(sfx.paddle_hit)
                    hit_side = side
                                
                # Right paddle (ball was moving right: direction < 90 or > 270)
                elif ball.direction < 90 or ball.direction > 270:
                    ball.x = paddle.rect.left - ball.radius
                    new_dir = (180 - ball.direction) + offset * 45
                    # Clamp to [105, 255] so it always goes left
                    new_dir = new_dir % 360
                    ball.direction = max(105, min(255, new_dir))    
                    sfx.play_sound(sfx.paddle_hit)  
                    hit_side = side
        return hit_side              

    def wall_collision_detection(ball: ball, field: GameField) -> None:
        """
        Check for collision between the ball and the top and bottom walls
        
        On collission: ball bounce.
        Args:
            ball(ball): the game ball of current game
            field(GameField): the game field of current game
        """
        if ball.y - ball.radius <= field.inner_rect.top or ball.y + ball.radius >= field.inner_rect.bottom:
            ball.direction = (360 - ball.direction) % 360  # Reverse the ball's vertical direction
            sfx.play_sound(sfx.wall_hit)
            

    def third_wall_collision_detection(ball:ball, field:GameField, is_single_player:bool):
      """
        Check for collision between the ball and the third wall of single player
        
        On collision: ball bounce.
        The left boundary remains a goal boundary.
      """

      if not is_single_player:
        return

      right_wall = field.rect.right - FIELD_SINGLE_PLAYER_RIGHT_WALL_THICKNESS // 2   # Calculate the inner edge of the thicker right wall

      if ball.x + ball.radius >= right_wall:   # Check whether the ball reaches the right wall
        if ball.direction < 90 or ball.direction > 270:   # Only bounce if the ball is moving towards the right
          ball.x = right_wall - ball.radius
          ball.direction = (180 - ball.direction) % 360  # Reverse the ball's horizontal direction
          sfx.play_sound(sfx.wall_hit)
        
    def gadget_collision_detection(ball: ball, gadget_rect: pygame.Rect | None) -> str | None:
        """
        Check for collision between the ball and a gadget.
        
        Args:
            ball (ball): The game ball.
            gadget_rect (pygame.Rect | None): The rectangle representing the gadget's position and size, or None if the gadget is not present.
            
        Returns:
            str | None: The player who hit the gadget, or None if no collision occurred.
        """
        if gadget_rect is None:
            return None
        
        ball_rect = pygame.Rect(
            ball.x - ball.radius,
            ball.y - ball.radius,
            ball.radius * 2,
            ball.radius * 2,
        )
        if not ball_rect.colliderect(gadget_rect):
            return None  # No collision

        if ball_rect.colliderect(gadget_rect):
            if ball.direction < 90 or ball.direction > 270:
                return "player1"  # Return the player who hit the gadget
            else:
                return "player2"  # Return the player who hit the gadget