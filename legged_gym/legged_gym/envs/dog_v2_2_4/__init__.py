from legged_gym.envs.base.legged_robot_config import LeggedRobotCfg, LeggedRobotCfgPPO

class DogV2Cfg( LeggedRobotCfg ):
    class init_state( LeggedRobotCfg.init_state ):
        pos = [0.0, 0.0, 0.35] # x,y,z [m]
        default_joint_angles = { # = target angles [rad] when action = 0.0
            'LF_HipA_joint': 0.0,
            'LF_HipF_joint': 0.0,
            'LF_Knee_joint': 0.0,
            'LR_HipA_joint': 0.0,
            'LR_HipF_joint': 0.0,
            'LR_Knee_joint': 0.0,
            'RF_HipA_joint': 0.0,
            'RF_HipF_joint': 0.0,
            'RF_Knee_joint': 0.0,
            'RR_HipA_joint': 0.0,
            'RR_HipF_joint': 0.0,
            'RR_Knee_joint': 0.0,
        }

    class control( LeggedRobotCfg.control ):
        control_type = 'P'
        stiffness = {'joint': 40.0}  # [N*m/rad]
        damping = {'joint': 1.0}     # [N*m*s/rad]
        action_scale = 0.25
        decimation = 4
        hip_reduction = 1.0

    class commands( LeggedRobotCfg.commands ):
        curriculum = True
        max_curriculum = 2.0
        num_commands = 4
        resampling_time = 10.
        heading_command = True
        class ranges( LeggedRobotCfg.commands.ranges):
            lin_vel_x = [-1.0, 1.0]
            lin_vel_y = [-1.0, 1.0]
            ang_vel_yaw = [-3.14, 3.14]
            heading = [-3.14, 3.14]

    class asset( LeggedRobotCfg.asset ):
        file = '{LEGGED_GYM_ROOT_DIR}/resources/robots/dog_v2_2_4/urdf/dog_v2_2_4.urdf'
        name = "dog_v2_2_4"
        foot_name = "Foot"
        penalize_contacts_on = ["HipA", "HipF", "Knee", "base"]
        terminate_after_contacts_on = ["base"]
        privileged_contacts_on = ["base", "HipA", "HipF", "Knee"]
        self_collisions = 1
        flip_visual_attachments = False

    class rewards( LeggedRobotCfg.rewards ):
        class scales:
            termination = -0.0
            tracking_lin_vel = 1.0
            tracking_ang_vel = 0.5
            lin_vel_z = -2.0
            ang_vel_xy = -0.05
            orientation = -0.2
            dof_acc = -2.5e-7
            joint_power = -2e-5
            base_height = -1.0
            foot_clearance = -0.01
            action_rate = -0.01
            smoothness = -0.01
            feet_air_time =  0.0
            collision = -0.0
            feet_stumble = -0.0
            stand_still = -0.
            torques = -0.0
            dof_vel = -0.0
            dof_pos_limits = -0.0
            dof_vel_limits = -0.0
            torque_limits = -0.0

        only_positive_rewards = False
        tracking_sigma = 0.25
        soft_dof_pos_limit = 1.
        soft_dof_vel_limit = 1.
        soft_torque_limit = 1.
        base_height_target = 0.25
        max_contact_force = 100.
        clearance_height_target = -0.20

class DogV2CfgPPO( LeggedRobotCfgPPO ):
    class algorithm( LeggedRobotCfgPPO.algorithm ):
        entropy_coef = 0.01
    class runner( LeggedRobotCfgPPO.runner ):
        run_name = ''
        experiment_name = 'rough_dog_v2_2_4'
