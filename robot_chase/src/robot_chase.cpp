#include <algorithm>
#include <chrono>
#include <cmath>
#include <memory>
#include <string>

#include <rclcpp/rclcpp.hpp>
#include <geometry_msgs/msg/twist.hpp>
#include <geometry_msgs/msg/transform_stamped.hpp>
#include <tf2/exceptions.h>
#include <tf2_ros/buffer.h>
#include <tf2_ros/transform_listener.h>

using namespace std::chrono_literals;

class RobotChase : public rclcpp::Node
{
    using Twist = geometry_msgs::msg::Twist;
    using TransformStamped = geometry_msgs::msg::TransformStamped;

    public:
        RobotChase() : Node("robot_chase_node")
        {
            tf_buffer_ = std::make_shared<tf2_ros::Buffer>(this->get_clock());
            tf_listener_ = std::make_shared<tf2_ros::TransformListener>(*tf_buffer_);

            publisher_ = this->create_publisher<Twist>(chaser_cmd_topic_, 10);

            timer_ = this->create_wall_timer(100ms, std::bind(&RobotChase::check_tf, this));
        }

    private:
        const std::string chaser_frame_ = "rick/base_link";
        const std::string target_frame_ = "morty/base_link";
        const std::string chaser_cmd_topic_ = "/rick/cmd_vel";

        std::shared_ptr<tf2_ros::Buffer> tf_buffer_;
        std::shared_ptr<tf2_ros::TransformListener> tf_listener_;
        rclcpp::TimerBase::SharedPtr timer_;
        rclcpp::Publisher<Twist>::SharedPtr publisher_;

        void check_tf()
        {
            TransformStamped tf;
            try {
                tf = tf_buffer_->lookupTransform(
                    chaser_frame_,
                    target_frame_,
                    tf2::TimePointZero);
            } catch (const tf2::TransformException &e) {
                RCLCPP_WARN(this->get_logger(), "Could not transform: %s", e.what());
                publish_velocity(0.0, 0.0);
                return;
            }

            // how far the target is ahead
            const double dx = tf.transform.translation.x;
            // how far the target is to the side
            const double dy = tf.transform.translation.y;

            const double error_distance = std::hypot(dx, dy);
            const double error_yaw = std::atan2(dy, dx);

            const double kp_yaw = 0.75;
            const double kp_distance = 1.25;
            const double follow_distance = 0.5;

            double linear = 0.0;
            double angular = 0.0;

            if (error_distance > follow_distance) {
                angular = kp_yaw * error_yaw;
                linear = kp_distance * error_distance * std::max(0.0, std::cos(error_yaw));
            }

            publish_velocity(linear, angular);
        }

        void publish_velocity(double linear, double angular)
        {
            Twist action;
            action.linear.x = linear;
            action.angular.z = angular;
            publisher_->publish(action);
        }
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<RobotChase>();
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}